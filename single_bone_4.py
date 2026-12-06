import util_afford
import util_exceptions
import util_snake
import util_traversal
import util_wait

# Constants ----

size = 16

# Entry Point ----

def run_to_target(target: int) -> bool:

	if (_is_complete(target)):
		return _target_met(target)

	_run(target)

	return _target_met(target)

# Primary Functionality ----

def _run(target: int):

	def _setup():

		clear()
		set_world_size(size) # type: ignore

		# Till everything
		util_traversal.all_cells_multi(till)

		util_wait.wait_till_im_last()

		return

	def _takedown():
		clear()
		util_traversal.go_home()
		set_world_size(0) # type: ignore
		return

	_setup()

	while not _is_complete(target):
		_cycle()

	_takedown()

	return

def _cycle():

	change_hat(Hats.Dinosaur_Hat)

	apple_pos: tuple[int, int] = measure() # type: ignore

	_seek_apples(apple_pos)

	change_hat(Hats.Straw_Hat)

	util_traversal.go_home()

	return

# Snake Stuff ----

def _seek_apples(initial_apple_pos: tuple[int, int]):

	apple_pos: tuple[int, int] = initial_apple_pos
	snake_length: int = 1
	facing = North

	while True:

		if util_snake.at_apple(apple_pos):
			apple_pos = measure() # type: ignore
			snake_length += 1
			quick_print(snake_length)

		facing = _next_direction(apple_pos, snake_length, facing)

		if not move(facing):
			break

	return

# We better not be at the same position as the apple
def _next_direction(apple_pos: tuple[int, int], length: int, facing: Direction) -> Direction:

	x, y = util_snake.get_pos()
	apple_x, apple_y = apple_pos
	end = get_world_size() - 1

	# Corners ----
	
	if (x == 0 and y == 0):
		return North
	if (x == 0 and y == end):
		return East
	if (x == end and y == end):
		return South
	if (x == end and y == 0):
		return West
	
	# Right or Bottom edge ----

	if (x == end):
		return South
	if (y == 0):
		return West

	# Apple is in row 0 ----

	if (apple_y == 0):
		return East

	# Apple behind us ----

	if (apple_x < x):
		return East

	# Apple same column ----

	if (apple_x == x):
		return _align_vertical(y, apple_y, facing)

	# Apple in front ----

	return _apple_in_front(y, apple_y, facing)

# y better not equal apple_y
def _align_vertical(y: int, apple_y: int, facing: Direction) -> Direction:

	# If we can't get move to the apple, go all the way around to 0,0
	if (facing == North and apple_y < y) or (facing == South and apple_y > y):
		return East

	if (apple_y < y):
		return South
	else:
		return North

# Note: Prioritize moving vertical first if we can.
def _apple_in_front(y: int, apple_y: int, facing: Direction) -> Direction:
	
	if y != apple_y:
		return _align_vertical(y, apple_y, facing)

	return East

# Aliases ----

def _is_complete(target: int) -> bool:
	return util_afford.is_complete(Items.Bone, target)

def _target_met(target: int) -> bool:
	return util_afford.target_met(Items.Bone, target)
