from snake_segment import SnakeSegment

class Snake:
    def __init__(
            self, 
            color="red", 
            border_color="white", 
            snake_segment_size = 1, 
            segment_inital_count = 3,
            segment_dimension = 20,
            window_height = 1000,
            window_width = 1000
        ):
        self.segments = []

        # Snake Configurations
        self.color = color
        self.snake_segment_size = snake_segment_size
        self.border_color = border_color
        self.snake_segment_size = snake_segment_size
        self.segment_inital_count = segment_inital_count
        self.segment_dimension = segment_dimension
        self.window_height = window_height
        self.window_width = window_width

        # Direction
        self.NORTH = 90 # UP
        self.EAST = 0 # RIGHT
        self.WEST = 180 # LEFT
        self.SOUTH = 270 # DOWN

        for _ in range(self.segment_inital_count):
           self.add_segment()

    def add_segment(self):
        segment = SnakeSegment(
            segment_size=self.snake_segment_size, 
            color=self.color, 
            border_color=self.border_color
        )
        segment_width = self.segment_dimension * segment.shapesize()[1]

        if len(self.segments) == 0:
            segment.goto(segment_width / 2, segment_width / 2)
            segment.setheading(self.EAST)
            self.snake_head = segment

        else:
            last_segment = self.segments[-1]

            last_x = last_segment.xcor()
            last_y = last_segment.ycor()

            segment.goto(last_x - segment_width, last_y)

        segment.showturtle()
        self.segments.append(segment)

    def move(self):
        last_x = self.snake_head.xcor()
        last_y = self.snake_head.ycor()
        for segment in self.segments:
            if segment == self.snake_head:
                segment_width = self.segment_dimension * segment.shapesize()[1]
                segment.forward(segment_width)
            else: 
                current_segment_x = segment.xcor()
                current_segment_y = segment.ycor()
                segment.goto(last_x, last_y)
                last_x = current_segment_x
                last_y = current_segment_y

    def is_collided_to_wall(self):
        head_postion_x = self.snake_head.xcor()
        head_postion_y = self.snake_head.ycor()

        collided_on_left = -(self.window_width / 2) + 10
        collided_on_right = (self.window_width / 2) - 10
        collided_on_bottom = -(self.window_height / 2) + 10
        collided_on_top = (self.window_height / 2) - 10

        if head_postion_x <= collided_on_left or head_postion_x >= collided_on_right:
            return True
        elif head_postion_y >= collided_on_top or head_postion_y <= collided_on_bottom:
            return True
        else:
            return False

    def is_collided_to_itself(self):
        snake_head = self.snake_head

        for segment_index in range(1, len(self.segments)):
            if snake_head.distance(self.segments[segment_index]) < 5:
                return True

        return False
                      
    def set_heading_north(self):
        heading = self.snake_head.heading()
        if heading == self.SOUTH:
            return 
        self.snake_head.setheading(self.NORTH)

    def set_heading_east(self):
        heading = self.snake_head.heading()
        if heading == self.WEST:
            return 
        self.snake_head.setheading(self.EAST)

    def set_heading_west(self):
        heading = self.snake_head.heading()
        if heading == self.EAST:
            return 
        self.snake_head.setheading(self.WEST)

    def set_heading_south(self):
        heading = self.snake_head.heading()
        if heading == self.NORTH:
            return 
        self.snake_head.setheading(self.SOUTH)

    def reset_snake(self):
        for segment in self.segments:
            segment.hideturtle()

        self.segments.clear()

        for _ in range(self.segment_inital_count):
            self.add_segment()