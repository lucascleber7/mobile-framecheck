extends Node

## Records elapsed time between _process callbacks, not GPU-only timing.
## A real rendered session is required for meaningful performance measurements.
@export var sample_count: int = 300
@export var warmup_frames: int = 30
var _samples: PackedFloat64Array = []
var _frames: int = 0
var _last_us: int = 0

func _process(_delta: float) -> void:
	var now_us := Time.get_ticks_usec()
	var elapsed_us := now_us - _last_us
	_last_us = now_us
	_frames += 1
	if _frames <= maxi(1, warmup_frames):
		return
	if elapsed_us > 0:
		_samples.append(elapsed_us / 1000.0)
	if _samples.size() >= maxi(1, sample_count):
		set_process(false)
		var f := FileAccess.open("user://framecheck.csv", FileAccess.WRITE)
		if f == null:
			push_error("Could not write framecheck.csv")
			if "--framecheck-exit" in OS.get_cmdline_user_args():
				get_tree().quit(2)
			return
		f.store_line("frame_ms")
		for sample in _samples:
			f.store_line(str(sample))
		f.close()
		print("FrameCheck CSV: ", ProjectSettings.globalize_path("user://framecheck.csv"))
		if "--framecheck-exit" in OS.get_cmdline_user_args():
			get_tree().quit()
