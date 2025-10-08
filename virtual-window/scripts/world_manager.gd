extends Node3D
class_name WorldManager

@export var max_fps := 10

func _ready():
	Engine.max_fps = max_fps
