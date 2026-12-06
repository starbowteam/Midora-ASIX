"""Components V2-карточки: цельные тёмные панели вместо классических эмбедов."""

from __future__ import annotations

import discord

from config import (
    FAMILY_BRAND_BANNER_URL,
    FAMQ_MEDIA_CHANNEL_ID,
    FAMQ_PANEL_CHANNEL_ID,
    FAMQ_RESULTS_CHANNEL_ID,
)


# Ссылка на регистрацию по промокоду. Пока пустая: старая вела на Majestic,
# для РМРП ссылку ещё не выдали — кнопки «Регистрация» временно скрыты.
REGISTER_URL = ""


def welcome_banner_file() -> discord.File | None:
    """Вложение с картинкой приветствия.

    Возвращает None: баннер теперь везде один и тот же анимированный GIF,
    подключённый по ссылке FAMILY_BRAND_BANNER_URL, поэтому вложение не нужно.
    Функция сохранена, чтобы не трогать вызовы в index.py и welcome.py.
    """
    return None


def large_separator() -> discord.ui.Separator:
    return discord.ui.Separator(visible=True, spacing=discord.SeparatorSpacing.large)


def small_separator() -> discord.ui.Separator:
    return discord.ui.Separator(visible=True, spacing=discord.SeparatorSpacing.small)


def brand_gallery() -> discord.ui.MediaGallery:
    return discord.ui.MediaGallery(discord.MediaGalleryItem(FAMILY_BRAND_BANNER_URL))


def welcome_gallery() -> discord.ui.MediaGallery:
    """Картинка приветствия — общий фирменный баннер семьи (GIF по ссылке)."""
    return discord.ui.MediaGallery(discord.MediaGalleryItem(FAMILY_BRAND_BANNER_URL))


class FamilyInfoCard(discord.ui.LayoutView):
    """Карточка «Информация о семье».

    Порядок элементов задан продуктом: заголовок → приветствие → промокод →
    каналы → баннер во всю ширину → кнопка регистрации. Всё внутри одного
    Container, поэтому Discord рисует это цельной тёмной панелью без цветной
    полосы слева (accent_colour намеренно не задан).
    """

    def __init__(
        self,
        *,
        applications_channel_id: int = FAMQ_PANEL_CHANNEL_ID,
        results_channel_id: int = FAMQ_RESULTS_CHANNEL_ID,
        media_channel_id: int = FAMQ_MEDIA_CHANNEL_ID,
    ) -> None:
        super().__init__(timeout=None)

        items: list[discord.ui.Item] = [
            discord.ui.TextDisplay("# Информация о семье"),
            large_separator(),
            discord.ui.TextDisplay("## Добро пожаловать в нашу семью на Арбат РМРП!"),
            large_separator(),
            discord.ui.TextDisplay(
                "## Наш семейный промокод `/promo FEDERAL`\n"
                "> Получай **$50.000** и **7 дней Premium**"
            ),
            large_separator(),
            discord.ui.TextDisplay(
                "## Каналы семьи\n"
                f"• **Заявки:** <#{applications_channel_id}>\n"
                f"• **Итог заявок:** <#{results_channel_id}>\n"
                f"• **MEDIA:** <#{media_channel_id}>"
            ),
            large_separator(),
            welcome_gallery(),
        ]
        # Кнопка появится, когда для РМРП выдадут ссылку регистрации (REGISTER_URL).
        if REGISTER_URL:
            items.append(
                discord.ui.ActionRow(
                    discord.ui.Button(
                        label="Регистрация",
                        emoji="🔗",
                        style=discord.ButtonStyle.link,
                        url=REGISTER_URL,
                    )
                )
            )

        card = discord.ui.Container(*items)
        self.add_item(card)
