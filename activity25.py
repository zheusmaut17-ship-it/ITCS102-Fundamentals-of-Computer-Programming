import pygame
import random

def start_game():
    print("Game Instructions:")
    print("")
    input("Press Enter to start playing...")

    # Start Pygame
    pygame.init()

    # Window size
    screen_width = 720
    screen_height = 480

    # Color settings
    black = pygame.Color(0, 0, 0)
    white = pygame.Color(255, 255, 255)
    red = pygame.Color(255, 0, 0)
    green = pygame.Color(0, 255, 0)

    # Create game screen
    pygame.display.set_caption("Snake Game")
    screen = pygame.display.set_mode((screen_width, screen_height))

    # Set game clock
    clock = pygame.time.Clock()

    # Snake settings
    head_position = [100, 50]
    snake_parts = [[100, 50], [90, 50], [80, 50]]
    game_speed = 15

    # Food settings
    food_location = [
        random.randrange(1, screen_width // 10) * 10,
        random.randrange(1, screen_height // 10) * 10
    ]
    food_visible = True

    # Starting movement
    movement = "RIGHT"
    next_movement = movement

    # Player points
    points = 0

    # End game function
    def end_game():
        font = pygame.font.SysFont("times new roman", 50)
        result = font.render("Your Score: " + str(points), True, red)
        result_rect = result.get_rect()
        result_rect.midtop = (screen_width / 2, screen_height / 4)

        screen.blit(result, result_rect)
        pygame.display.flip()
        pygame.time.wait(2000)
        pygame.quit()
        quit()

    # Game execution loop
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP or event.key == ord('w'):
                    next_movement = "UP"

                if event.key == pygame.K_DOWN or event.key == ord('s'):
                    next_movement = "DOWN"

                if event.key == pygame.K_LEFT or event.key == ord('a'):
                    next_movement = "LEFT"

                if event.key == pygame.K_RIGHT or event.key == ord('d'):
                    next_movement = "RIGHT"

        # Check movement direction
        if next_movement == "UP" and movement != "DOWN":
            movement = "UP"

        if next_movement == "DOWN" and movement != "UP":
            movement = "DOWN"

        if next_movement == "LEFT" and movement != "RIGHT":
            movement = "LEFT"

        if next_movement == "RIGHT" and movement != "LEFT":
            movement = "RIGHT"

        # Update snake position
        if movement == "UP":
            head_position[1] -= 10

        if movement == "DOWN":
            head_position[1] += 10

        if movement == "LEFT":
            head_position[0] -= 10

        if movement == "RIGHT":
            head_position[0] += 10

        # Add new snake segment
        snake_parts.insert(0, list(head_position))

        if head_position[0] == food_location[0] and head_position[1] == food_location[1]:
            points += 10
            food_visible = False
        else:
            snake_parts.pop()

        # Generate another food
        if not food_visible:
            food_location = [
                random.randrange(1, screen_width // 10) * 10,
                random.randrange(1, screen_height // 10) * 10
            ]

        food_visible = True

        # Display game objects
        screen.fill(black)

        for part in snake_parts:
            pygame.draw.rect(
                screen, green,
                pygame.Rect(part[0], part[1], 10, 10)
            )

        pygame.draw.rect(
            screen, red,
            pygame.Rect(food_location[0], food_location[1], 10, 10)
        )

        # Check screen boundaries
        if head_position[0] < 0 or head_position[0] > screen_width - 10:
            end_game()

        if head_position[1] < 0 or head_position[1] > screen_height - 10:
            end_game()

        # Check if snake hits itself
        for part in snake_parts[1:]:
            if head_position[0] == part[0] and head_position[1] == part[1]:
                end_game()

        # Show current score
        font = pygame.font.SysFont("times new roman", 20)
        score_text = font.render("Score: " + str(points), True, white)
        score_position = score_text.get_rect()

        screen.blit(score_text, score_position)

        # Update display
        pygame.display.update()

        # Set game frame rate
        clock.tick(game_speed)
