import pygame
import random
import sys
import math

pygame.init()

WIDTH, HEIGHT = 1200, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Smart Traffic Management System")

clock = pygame.time.Clock()

# Colors
SKY = (145, 205, 230)
ROAD = (48, 51, 58)
WHITE = (245, 245, 245)
BLACK = (20, 20, 25)
GREEN = (55, 145, 75)
YELLOW = (255, 205, 30)
RED = (235, 45, 45)

font = pygame.font.SysFont("arial", 23, bold=True)
small = pygame.font.SysFont("arial", 16, bold=True)

# Traffic system
signal = "GREEN"
timer = 0
violations = 0
vehicle_count = 0

cars = []

def add_vehicle(kind):
    if kind == "CAR":
        color = random.choice([
            (40, 130, 255),
            (245, 180, 30),
            (230, 70, 70),
            (240, 240, 240)
        ])
        speed = 3
        width, height = 65, 35

    elif kind == "BIKE":
        color = (255, 145, 20)
        speed = 4
        width, height = 42, 25

    else:
        color = (35, 180, 120)
        speed = 2
        width, height = 100, 42

    cars.append({
        "x": random.randint(-400, -100),
        "y": random.choice([300, 370]),
        "speed": speed,
        "color": color,
        "kind": kind,
        "width": width,
        "height": height
    })

add_vehicle("CAR")
add_vehicle("BIKE")
add_vehicle("BUS")
add_vehicle("CAR")

def draw_text(text, x, y, color=WHITE):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def draw_buildings():
    buildings = [
        (25, 100, 170, 110),
        (230, 100, 160, 110),
        (800, 100, 150, 110),
        (990, 100, 170, 110)
    ]

    for x, y, w, h in buildings:
        pygame.draw.rect(screen, (100, 120, 145),
                         (x, y, w, h), border_radius=8)

        for wx in range(x + 15, x + w - 10, 35):
            for wy in range(y + 15, y + h - 10, 35):
                pygame.draw.rect(screen, (210, 230, 245),
                                 (wx, wy, 17, 17))

def draw_road():
    pygame.draw.rect(screen, ROAD, (0, 260, WIDTH, 230))

    # Road lanes
    for x in range(0, WIDTH, 80):
        pygame.draw.line(screen, YELLOW,
                         (x, 375), (x + 40, 375), 4)

    # Stop line
    pygame.draw.line(screen, WHITE,
                     (780, 260), (780, 490), 5)

    # Zebra crossing
    for x in range(680, 780, 20):
        pygame.draw.rect(screen, WHITE,
                         (x, 265, 10, 220))

def draw_vehicle(vehicle):
    x = int(vehicle["x"])
    y = vehicle["y"]
    w = vehicle["width"]
    h = vehicle["height"]

    if vehicle["kind"] == "BIKE":
        pygame.draw.circle(screen, BLACK, (x + 9, y + 22), 7)
        pygame.draw.circle(screen, BLACK, (x + 32, y + 22), 7)
        pygame.draw.line(screen, vehicle["color"],
                         (x + 9, y + 18), (x + 32, y + 18), 6)
        pygame.draw.circle(screen, (255, 220, 180),
                           (x + 20, y + 5), 8)
    else:
        pygame.draw.rect(screen, vehicle["color"],
                         (x, y, w, h), border_radius=9)

        pygame.draw.rect(screen, (175, 220, 245),
                         (x + 10, y + 5, w - 25, h - 12),
                         border_radius=5)

        pygame.draw.circle(screen, BLACK,
                           (x + 14, y + h), 7)
        pygame.draw.circle(screen, BLACK,
                           (x + w - 14, y + h), 7)

def draw_signal():
    pygame.draw.rect(screen, BLACK,
                     (1030, 225, 85, 220), border_radius=15)

    lights = [
        (RED, 265, "RED"),
        (YELLOW, 335, "YELLOW"),
        (GREEN, 405, "GREEN")
    ]

    for color, y, name in lights:
        active = signal == name
        pygame.draw.circle(
            screen,
            color if active else (65, 65, 65),
            (1072, y), 23
        )

def draw_pedestrian():
    pygame.draw.circle(screen, (255, 195, 145),
                       (730, 535), 13)

    pygame.draw.line(screen, (30, 30, 40),
                     (730, 550), (730, 590), 5)

    pygame.draw.line(screen, (30, 30, 40),
                     (730, 560), (710, 575), 5)

    pygame.draw.line(screen, (30, 30, 40),
                     (730, 560), (750, 575), 5)

def draw_dashboard():
    pygame.draw.rect(screen, (20, 30, 48),
                     (0, 0, WIDTH, 80))

    draw_text("AI SMART TRAFFIC CONTROL", 25, 18)
    draw_text("SIGNAL: " + signal, 450, 18, YELLOW)
    draw_text("VEHICLES: " + str(len(cars)), 700, 18)
    draw_text("VIOLATIONS: " + str(violations), 950, 18, RED)

def update_signal():
    global timer, signal

    timer += 1

    if timer < 240:
        signal = "GREEN"
    elif timer < 300:
        signal = "YELLOW"
    elif timer < 480:
        signal = "RED"
    else:
        timer = 0

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_1:
                add_vehicle("CAR")

            if event.key == pygame.K_2:
                add_vehicle("BIKE")

            if event.key == pygame.K_3:
                add_vehicle("BUS")

    update_signal()

    screen.fill(SKY)

    draw_buildings()
    draw_road()

    for vehicle in cars:
        stop_position = 780 - vehicle["width"]

        # Stop vehicles when signal is RED
        if signal == "RED" and vehicle["x"] >= stop_position - 10:
            vehicle["speed"] = 0

        elif signal == "YELLOW":
            vehicle["speed"] = 0

        else:
            vehicle["speed"] = (
                2 if vehicle["kind"] == "BUS" else
                4 if vehicle["kind"] == "BIKE" else 3
            )

        vehicle["x"] += vehicle["speed"]

        if vehicle["x"] > WIDTH:
            vehicle["x"] = -150

        draw_vehicle(vehicle)

    draw_pedestrian()
    draw_signal()
    draw_dashboard()

    pygame.display.flip()

pygame.quit()
sys.exit()