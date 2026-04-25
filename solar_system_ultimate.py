import pygame
import math
import random

pygame.init()

WIDTH = 1200
HEIGHT = 900

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Solar System")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 14)

center_x = WIDTH // 2
center_y = HEIGHT // 2

camera_x = 0
camera_y = 0
zoom = 1


stars = []
for i in range(400):
    stars.append([
        random.randint(-2000, 2000),
        random.randint(-2000, 2000),
        random.randint(1, 3)
    ])


asteroids = []
for i in range(120):
    angle = random.random() * math.pi * 2
    distance = random.randint(260, 280)
    speed = random.uniform(0.002, 0.01)

    asteroids.append([angle, distance, speed])


planets = [
    {"name":"Mercury","radius":80,"size":5,"speed":0.04,"color":(200,200,200),"angle":0},
    {"name":"Venus","radius":120,"size":8,"speed":0.03,"color":(255,200,100),"angle":0},
    {"name":"Earth","radius":170,"size":9,"speed":0.02,"color":(100,150,255),"angle":0},
    {"name":"Mars","radius":220,"size":7,"speed":0.018,"color":(255,100,80),"angle":0},
    {"name":"Jupiter","radius":300,"size":18,"speed":0.01,"color":(230,180,120),"angle":0},
    {"name":"Saturn","radius":380,"size":16,"speed":0.008,"color":(210,180,120),"angle":0},
    {"name":"Uranus","radius":450,"size":13,"speed":0.006,"color":(150,220,220),"angle":0},
    {"name":"Neptune","radius":520,"size":13,"speed":0.005,"color":(80,120,255),"angle":0}
]

moon_angle = 0

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEWHEEL:
            zoom += event.y * 0.1
            if zoom < 0.3:
                zoom = 0.3


    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        camera_y += 10
    if keys[pygame.K_s]:
        camera_y -= 10
    if keys[pygame.K_a]:
        camera_x += 10
    if keys[pygame.K_d]:
        camera_x -= 10

    screen.fill((5,5,20))

    
    for star in stars:
        x = star[0] + center_x + camera_x
        y = star[1] + center_y + camera_y
        pygame.draw.circle(screen, (255,255,255), (int(x),int(y)), star[2])

    
    pygame.draw.circle(
        screen,
        (255,220,50),
        (center_x+camera_x, center_y+camera_y),
        40
    )

    earth_x = 0
    earth_y = 0

    for asteroid in asteroids:
        asteroid[0] += asteroid[2]

        x = center_x + camera_x + asteroid[1]*zoom*math.cos(asteroid[0])
        y = center_y + camera_y + asteroid[1]*zoom*math.sin(asteroid[0])

        pygame.draw.circle(screen, (150,150,150), (int(x),int(y)), 2)

    
    for planet in planets:

        orbit = planet["radius"] * zoom

        pygame.draw.circle(
            screen,
            (70,70,70),
            (center_x+camera_x, center_y+camera_y),
            int(orbit),
            1
        )

        x = center_x + camera_x + orbit * math.cos(planet["angle"])
        y = center_y + camera_y + orbit * math.sin(planet["angle"])

        pygame.draw.circle(
            screen,
            planet["color"],
            (int(x), int(y)),
            planet["size"]
        )

       
        text = font.render(planet["name"], True, (255,255,255))
        screen.blit(text, (x+10, y))

        if planet["name"] == "Earth":
            earth_x = x
            earth_y = y

        
        if planet["name"] == "Saturn":
            pygame.draw.ellipse(
                screen,
                (200,200,150),
                (int(x-22), int(y-8), 44, 16),
                2
            )

        planet["angle"] += planet["speed"]

   
    moon_radius = 25
    moon_x = earth_x + moon_radius * math.cos(moon_angle)
    moon_y = earth_y + moon_radius * math.sin(moon_angle)

    pygame.draw.circle(screen, (200,200,200), (int(moon_x), int(moon_y)), 4)

    moon_angle += 0.05

    pygame.display.update()
    clock.tick(60)

pygame.quit()
 