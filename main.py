import pygame
import os
from models import Farmer
from store import Store
from time_manager import TimeManager
from message_handler import MessageHandler
from map import Map
from menu import MainMenu


def main():
    pygame.init()
    screen = pygame.display.set_mode((1200, 654))
    pygame.display.set_caption("Симулятор фермы")
    clock = pygame.time.Clock()

    font_path = "PixelifySans-VariableFont_wght.ttf"
    message_font = pygame.font.Font(font_path, 32)
    status_font = pygame.font.Font(font_path, 19)

    menu = MainMenu(screen, font_path)
    in_menu = True

    while in_menu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            elif event.type == pygame.MOUSEBUTTONDOWN:
                result = menu.handle_click(event.pos)

                if result == "start":
                    in_menu = False

                elif result == "quit":
                    pygame.quit()
                    return

        menu.draw()
        pygame.display.flip()
        clock.tick(30)

    asset_path = os.path.join(
        os.path.dirname(__file__), "assets"
    )

    images = {
        "carrot": {
            0: pygame.image.load(os.path.join(asset_path, "carrot1.png")),
            1: pygame.image.load(os.path.join(asset_path, "carrot2.png")),
            2: pygame.image.load(os.path.join(asset_path, "carrot3.png"))
        },
        "potato": {
            0: pygame.image.load(os.path.join(asset_path, "potato1.png")),
            1: pygame.image.load(os.path.join(asset_path, "potato2.png")),
            2: pygame.image.load(os.path.join(asset_path, "potato3.png"))
        },
        "onion": {
            0: pygame.image.load(os.path.join(asset_path, "onion1.png")),
            1: pygame.image.load(os.path.join(asset_path, "onion2.png")),
            2: pygame.image.load(os.path.join(asset_path, "onion3.png"))
        },
        "potato_card": pygame.image.load(os.path.join(asset_path, "potato.png")),
        "onion_card": pygame.image.load(os.path.join(asset_path, "onion.png")),
        "carrot_card": pygame.image.load(os.path.join(asset_path, "carrot.png")),
        "background1": pygame.image.load(os.path.join(asset_path, "background1.png")),
        "background2": pygame.image.load(os.path.join(asset_path, "background2.png")),
        "box": pygame.image.load(os.path.join(asset_path, "box.png")),
        "cow": pygame.image.load(os.path.join(asset_path, "cow.png")),
        "chicken": pygame.image.load(os.path.join(asset_path, "chicken.png")),
        "farmer": pygame.transform.scale(
            pygame.image.load(os.path.join(asset_path, "farmer.png")),
            (50, 60)
        ),
        "store": pygame.transform.scale(
            pygame.image.load(os.path.join(asset_path, "store.png")),
            (400, 400)
        )
    }

    farmer = Farmer("Ivan", 250, 240)
    time_manager = TimeManager()
    store = Store(images, time_manager)
    message_handler = MessageHandler()

    map = Map(screen, images, message_font, status_font)

    store_message = ""
    store_message_until = 0

    MESSAGE_DURATION = 30

    store_zone = map.store_zone
    box_zone = map.box_zone

    show_store = False
    running = True

    def check_collision(new_x, new_y):
        return False

    while running:

        farmer_rect = images["farmer"].get_rect(
            topleft=(farmer.x, farmer.y)
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                print("Нажата клавиша:", pygame.key.name(event.key))
                print("Координаты фермера:", farmer.x, farmer.y)

                # Открытие магазина
                if event.key == pygame.K_b:

                    if show_store:
                        show_store = False
                        store_message = ""

                    elif store_zone.colliderect(farmer_rect):
                        show_store = True
                        store_message = ""

                    else:
                        message_handler.add_message(
                            "Подойдите ближе к магазину",
                            MESSAGE_DURATION
                        )

                # Закрытие магазина через Escape
                elif event.key == pygame.K_ESCAPE:
                    show_store = False
                    store_message = ""

                # Сбор продуктов животных
                elif event.key == pygame.K_f:
                    messages = farmer.collect_products()
                    message_handler.add_message(
                        "\n".join(messages),
                        MESSAGE_DURATION
                    )

                # Кормление кур
                elif event.key == pygame.K_c:
                    found = False

                    for animal in farmer.animals:
                        if animal.name.lower() == "курица" and animal.is_near(farmer):
                            found = True

                            if animal.feed():
                                message_handler.add_message(
                                    "Курица накормлена",
                                    MESSAGE_DURATION
                                )
                            else:
                                message_handler.add_message(
                                    "Курица не голодна",
                                    MESSAGE_DURATION
                                )

                    if not found:
                        message_handler.add_message(
                            "Нет кур рядом",
                            MESSAGE_DURATION
                        )

                # Проверка состояния животных
                elif event.key == pygame.K_a:
                    messages = farmer.check_animals_status()
                    message_handler.add_message(
                        "\n".join(messages),
                        MESSAGE_DURATION
                    )

                # Кормление коров
                elif event.key == pygame.K_v:
                    found = False

                    for animal in farmer.animals:
                        if animal.name.lower() == "корова" and animal.is_near(farmer):
                            found = True

                            if animal.feed():
                                message_handler.add_message(
                                    "Корова накормлена",
                                    MESSAGE_DURATION
                                )
                            else:
                                message_handler.add_message(
                                    "Корова не голодна",
                                    MESSAGE_DURATION
                                )

                            break

                    if not found:
                        message_handler.add_message(
                            "Нет коров рядом",
                            MESSAGE_DURATION
                        )

                # Полив растений
                elif event.key == pygame.K_w:
                    watered = False

                    for i, plant in enumerate(farmer.plants):
                        if plant.is_near(farmer):
                            message = farmer.water_plant(i)
                            message_handler.add_message(
                                message,
                                MESSAGE_DURATION
                            )
                            watered = True
                            break

                    if not watered:
                        message_handler.add_message(
                            "Подойдите ближе к растению",
                            MESSAGE_DURATION
                        )

                # Сбор урожая
                elif event.key == pygame.K_h:
                    harvested = False

                    for i, plant in enumerate(farmer.plants):
                        if plant.is_near(farmer):
                            message = farmer.harvest_plant(i)
                            message_handler.add_message(
                                message,
                                MESSAGE_DURATION
                            )
                            harvested = True
                            break

                    if not harvested:
                        message_handler.add_message(
                            "Нет растений рядом",
                            MESSAGE_DURATION
                        )

                # Проверка состояния растений
                elif event.key == pygame.K_s:
                    messages = farmer.check_plants_status()
                    message_handler.add_message(
                        "\n".join(messages),
                        MESSAGE_DURATION
                    )

                # Продажа продуктов
                elif event.key == pygame.K_p:

                    if box_zone.colliderect(farmer_rect):

                        total = farmer.sell_products()

                        if total > 0:
                            message_handler.add_message(
                                f"Сумма продажи: {total}",
                                MESSAGE_DURATION
                            )
                        else:
                            message_handler.add_message(
                                "Нет продукции для продажи",
                                MESSAGE_DURATION
                            )

                    else:
                        message_handler.add_message(
                            "Идите к ящику для продажи",
                            MESSAGE_DURATION
                        )

            # Покупки в магазине
            elif event.type == pygame.MOUSEBUTTONDOWN and show_store:

                if event.button == 1:
                    result = store.handle_click(
                        event.pos, farmer, map
                    )

                    if result is False:
                        show_store = False
                        store_message = ""

                    elif result:
                        store_message = result
                        store_message_until = pygame.time.get_ticks() + 2000

        # Удаление сообщения магазина через 2 секунды
        if store_message and pygame.time.get_ticks() >= store_message_until:
            store_message = ""

        # Передвижение фермера
        keys = pygame.key.get_pressed()
        new_x, new_y = farmer.x, farmer.y

        if not show_store:

            if keys[pygame.K_UP]:
                new_y -= 5

            if keys[pygame.K_DOWN]:
                new_y += 5

            if keys[pygame.K_LEFT]:
                new_x -= 5

            if keys[pygame.K_RIGHT]:
                new_x += 5

        if not check_collision(new_x, new_y):
            farmer.x, farmer.y = new_x, new_y

        time_manager.advance_time(farmer)

        # Отрисовка после обработки событий
        map.draw(
            farmer,
            store,
            time_manager,
            show_store,
            store_message,
            message_handler
        )

        message_handler.update()

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()