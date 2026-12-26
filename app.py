from __future__ import annotations

import os
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

from PySide6.QtCore import Qt, QUrl, QSettings, QSize, QTimer, QPoint
from PySide6.QtGui import QPixmap, QPainter, QBrush, QColor, QFont, QPolygon
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QFrame,
    QLabel,
    QPushButton,
    QToolButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QStackedWidget,
    QListWidget,
    QListWidgetItem,
    QFileDialog,
    QMessageBox,
    QLineEdit,
    QSlider,
    QComboBox,
    QScrollArea,
    QDialog,
    QSizePolicy,
    QSpacerItem,
)

APP_NAME = "Aura Media"
APP_ORG = "AuraStudio"
APP_VERSION = "0.1.0"

VIDEO_EXTENSIONS = {
    ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".webm", ".m4v", ".mpg",
    ".mpeg", ".ts", ".mts", ".m2ts", ".3gp", ".flv", ".ogv",
}
AUDIO_EXTENSIONS = {
    ".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg", ".opus", ".wma",
    ".aiff", ".alac",
}
IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tif", ".tiff",
    ".ico",
}
MEDIA_EXTENSIONS = VIDEO_EXTENSIONS | AUDIO_EXTENSIONS | IMAGE_EXTENSIONS

DARK_STYLE = """
QWidget {
    background: #101318;
    color: #edf1f7;
    font-family: "Segoe UI", "Arial";
    font-size: 10pt;
}
QFrame#Sidebar { background: #151a22; border-right: 1px solid #252d39; }
QFrame#Topbar { background: #151a22; border-bottom: 1px solid #252d39; }
QLabel#Brand { font-size: 19pt; font-weight: 700; color: #ffffff; }
QLabel#BrandAccent { color: #54d6a1; }
QLabel#PageTitle { font-size: 22pt; font-weight: 700; color: #f7f9fc; }
QLabel#Muted { color: #9ca8b8; }
QLabel#SectionTitle { font-size: 13pt; font-weight: 650; color: #f1f4f8; }
QPushButton, QToolButton {
    background: #202734; border: 1px solid #303b4a; border-radius: 9px;
    padding: 9px 13px; color: #ecf1f7;
}
QPushButton:hover, QToolButton:hover { background: #293545; border-color: #4c5d70; }
QPushButton:pressed, QToolButton:pressed { background: #1a222e; }
QPushButton#Primary { background: #39b985; color: #08150f; border: none; font-weight: 700; }
QPushButton#Primary:hover { background: #54d6a1; }
QPushButton#NavButton { text-align: left; padding: 12px 14px; border: none; background: transparent; color: #aeb9c8; }
QPushButton#NavButton:hover { background: #202a37; color: #ffffff; }
QPushButton#NavButton:checked { background: #1c3a32; color: #6ce5b4; border-left: 3px solid #54d6a1; }
QLineEdit, QComboBox {
    background: #1b222d; border: 1px solid #303b4a; border-radius: 9px;
    padding: 9px 11px; selection-background-color: #39b985;
}
QLineEdit:focus, QComboBox:focus { border: 1px solid #54d6a1; }
QListWidget { background: #151a22; border: 1px solid #252d39; border-radius: 12px; padding: 8px; }
QListWidget::item { padding: 9px; border-radius: 7px; }
QListWidget::item:hover { background: #202a37; }
QListWidget::item:selected { background: #1c3a32; color: #78e7bb; }
QSlider::groove:horizontal { height: 5px; background: #344052; border-radius: 2px; }
QSlider::sub-page:horizontal { background: #54d6a1; border-radius: 2px; }
QSlider::handle:horizontal { background: #e8fff5; width: 13px; margin: -5px 0; border-radius: 6px; }
QScrollArea { border: none; background: transparent; }
QFrame#Panel, QFrame#StatCard, QFrame#MediaCard { background: #171e28; border: 1px solid #283342; border-radius: 14px; }
QFrame#VideoSurface { background: #05070a; border: 1px solid #242c37; border-radius: 12px; }
QLabel#BigNumber { font-size: 25pt; font-weight: 700; color: #ffffff; }
QLabel#MediaTitle { font-weight: 650; color: #f3f6fa; }
QLabel#VideoPlaceholder { color: #8e9bab; font-size: 14pt; }
QComboBox QAbstractItemView { background: #1b222d; selection-background-color: #1c3a32; }
"""

LIGHT_STYLE = """
QWidget { background: #f3f6fa; color: #1d2733; font-family: "Segoe UI", "Arial"; font-size: 10pt; }
QFrame#Sidebar { background: #ffffff; border-right: 1px solid #dfe5ec; }
QFrame#Topbar { background: #ffffff; border-bottom: 1px solid #dfe5ec; }
QLabel#Brand { font-size: 19pt; font-weight: 700; color: #17212b; }
QLabel#BrandAccent { color: #159b6c; }
QLabel#PageTitle { font-size: 22pt; font-weight: 700; color: #17212b; }
QLabel#Muted { color: #687789; }
QLabel#SectionTitle { font-size: 13pt; font-weight: 650; color: #263342; }
QPushButton, QToolButton { background: #edf1f6; border: 1px solid #d8e0e9; border-radius: 9px; padding: 9px 13px; color: #243140; }
QPushButton:hover, QToolButton:hover { background: #e3eaf2; }
QPushButton#Primary { background: #159b6c; color: white; border: none; font-weight: 700; }
QPushButton#Primary:hover { background: #0f875d; }
QPushButton#NavButton { text-align: left; padding: 12px 14px; border: none; background: transparent; color: #536273; }
QPushButton#NavButton:hover { background: #edf2f7; color: #1f2b38; }
QPushButton#NavButton:checked { background: #e0f4eb; color: #08774f; border-left: 3px solid #159b6c; }
QLineEdit, QComboBox { background: #ffffff; border: 1px solid #d8e0e9; border-radius: 9px; padding: 9px 11px; }
QLineEdit:focus, QComboBox:focus { border: 1px solid #159b6c; }
QListWidget { background: #ffffff; border: 1px solid #dfe5ec; border-radius: 12px; padding: 8px; }
QListWidget::item { padding: 9px; border-radius: 7px; }
QListWidget::item:hover { background: #edf2f7; }
QListWidget::item:selected { background: #e0f4eb; color: #08774f; }
QSlider::groove:horizontal { height: 5px; background: #d4dce6; border-radius: 2px; }
QSlider::sub-page:horizontal { background: #159b6c; border-radius: 2px; }
QSlider::handle:horizontal { background: #ffffff; border: 1px solid #159b6c; width: 13px; margin: -5px 0; border-radius: 6px; }
QScrollArea { border: none; background: transparent; }
QFrame#Panel, QFrame#StatCard, QFrame#MediaCard { background: #ffffff; border: 1px solid #dfe5ec; border-radius: 14px; }
QFrame#VideoSurface { background: #090c10; border: 1px solid #ccd5df; border-radius: 12px; }
QLabel#BigNumber { font-size: 25pt; font-weight: 700; color: #17212b; }
QLabel#MediaTitle { font-weight: 650; color: #263342; }
QLabel#VideoPlaceholder { color: #a9b5c3; font-size: 14pt; }
"""


@dataclass
class MediaEntry:
    path: str
    kind: str  # video, audio, image


def media_kind(path: str) -> Optional[str]:
    suffix = Path(path).suffix.lower()
    if suffix in VIDEO_EXTENSIONS:
        return "video"
    if suffix in AUDIO_EXTENSIONS:
        return "audio"
    if suffix in IMAGE_EXTENSIONS:
        return "image"
    return None


def format_time(milliseconds: int) -> str:
    seconds = max(0, int(milliseconds / 1000))
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    if hours:
        return f"{hours:02}:{minutes:02}:{seconds:02}"
    return f"{minutes:02}:{seconds:02}"


class ImageViewer(QDialog):
    def __init__(self, image_path: str, parent: QWidget | None = None):
        super().__init__(parent)
        self.image_path = image_path
        self.setWindowTitle(Path(image_path).name)
        self.resize(960, 680)
        self.setModal(True)
        self.setStyleSheet("QDialog { background: #080b10; color: white; }")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        self.image_label = QLabel(alignment=Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMinimumSize(200, 150)
        self.image_label.setStyleSheet("background: #080b10;")
        layout.addWidget(self.image_label, 1)
        self._load_scaled()

    def _load_scaled(self) -> None:
        pixmap = QPixmap(self.image_path)
        if not pixmap.isNull():
            self.image_label.setPixmap(
                pixmap.scaled(
                    self.image_label.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

    def resizeEvent(self, event) -> None:  # noqa: N802
        super().resizeEvent(event)
        self._load_scaled()


class MainWindow(QMainWindow):
    def __init__(self, startup_file: str | None = None):
        super().__init__()
        self.settings = QSettings(APP_ORG, APP_NAME)
        self.entries: dict[str, MediaEntry] = {}
        self.current_path: str | None = None
        self.duration = 0
        self.is_seeking = False
        self.current_theme = str(self.settings.value("ui/theme", "dark"))

        self.setWindowTitle(APP_NAME)
        self.setMinimumSize(820, 560)
        self._restore_window_geometry()

        self.player = QMediaPlayer(self)
        self.audio_output = QAudioOutput(self)
        self.player.setAudioOutput(self.audio_output)
        self.player.errorOccurred.connect(self._on_player_error)
        self.player.durationChanged.connect(self._on_duration_changed)
        self.player.positionChanged.connect(self._on_position_changed)
        self.player.playbackStateChanged.connect(self._on_playback_state_changed)

        self._build_ui()
        self._apply_theme()
        self._connect_signals()
        self._load_saved_folders()
        self._update_library_counts()

        if startup_file and os.path.isfile(startup_file):
            QTimer.singleShot(250, lambda: self.open_path(startup_file))

    def _restore_window_geometry(self) -> None:
        geometry = self.settings.value("window/geometry")
        if geometry:
            self.restoreGeometry(geometry)
        else:
            screen = QApplication.primaryScreen()
            if screen:
                available = screen.availableGeometry()
                width = min(1220, max(820, int(available.width() * 0.82)))
                height = min(820, max(560, int(available.height() * 0.82)))
                self.resize(width, height)
                self.move(
                    available.x() + max(0, (available.width() - width) // 2),
                    available.y() + max(0, (available.height() - height) // 2),
                )

    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.sidebar = QFrame(objectName="Sidebar")
        self.sidebar.setFixedWidth(220)
        side_layout = QVBoxLayout(self.sidebar)
        side_layout.setContentsMargins(16, 22, 16, 18)
        side_layout.setSpacing(8)

        brand = QLabel("AURA <span style='color:#54d6a1'>MEDIA</span>")
        brand.setObjectName("Brand")
        brand.setTextFormat(Qt.TextFormat.RichText)
        side_layout.addWidget(brand)
        side_layout.addSpacing(22)

        self.nav_buttons: dict[str, QPushButton] = {}
        for key, label in [
            ("home", "⌂   Inicio"),
            ("library", "▤   Biblioteca"),
            ("player", "▶   Reproductor"),
            ("gallery", "▦   Galería"),
            ("settings", "⚙   Ajustes"),
        ]:
            button = QPushButton(label)
            button.setObjectName("NavButton")
            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            self.nav_buttons[key] = button
            side_layout.addWidget(button)

        side_layout.addItem(QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        self.sidebar_status = QLabel("Tu contenido, en un solo lugar")
        self.sidebar_status.setObjectName("Muted")
        self.sidebar_status.setWordWrap(True)
        side_layout.addWidget(self.sidebar_status)
        root.addWidget(self.sidebar)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        topbar = QFrame(objectName="Topbar")
        top_layout = QHBoxLayout(topbar)
        top_layout.setContentsMargins(24, 12, 24, 12)
        self.page_hint = QLabel("Tu centro multimedia")
        self.page_hint.setObjectName("Muted")
        top_layout.addWidget(self.page_hint)
        top_layout.addItem(QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Buscar en tu biblioteca…")
        self.search_box.setClearButtonEnabled(True)
        self.search_box.setMaximumWidth(330)
        top_layout.addWidget(self.search_box)
        self.open_button = QPushButton("＋  Abrir archivos")
        self.open_button.setObjectName("Primary")
        top_layout.addWidget(self.open_button)
        content_layout.addWidget(topbar)

        self.pages = QStackedWidget()
        self.home_page = self._make_home_page()
        self.library_page = self._make_library_page()
        self.player_page = self._make_player_page()
        self.gallery_page = self._make_gallery_page()
        self.settings_page = self._make_settings_page()
        for page in [self.home_page, self.library_page, self.player_page, self.gallery_page, self.settings_page]:
            self.pages.addWidget(page)
        content_layout.addWidget(self.pages, 1)
        root.addWidget(content, 1)
        self._show_page("home")

    def _page_container(self, title: str, subtitle: str = "") -> tuple[QWidget, QVBoxLayout]:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(28, 26, 28, 26)
        layout.setSpacing(16)
        heading = QLabel(title)
        heading.setObjectName("PageTitle")
        layout.addWidget(heading)
        if subtitle:
            sub = QLabel(subtitle)
            sub.setObjectName("Muted")
            layout.addWidget(sub)
        return page, layout

    def _make_home_page(self) -> QWidget:
        page, layout = self._page_container("Todo tu entretenimiento", "Reproduce música y video, y explora tus fotografías desde una sola aplicación.")

        stats = QHBoxLayout()
        self.video_count = self._stat_card("VIDEOS", "0")
        self.audio_count = self._stat_card("MÚSICA", "0")
        self.image_count = self._stat_card("FOTOS", "0")
        stats.addWidget(self.video_count[0])
        stats.addWidget(self.audio_count[0])
        stats.addWidget(self.image_count[0])
        layout.addLayout(stats)

        panel = QFrame(objectName="Panel")
        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(22, 20, 22, 20)
        panel_layout.setSpacing(12)
        welcome = QLabel("Empieza con tu biblioteca")
        welcome.setObjectName("SectionTitle")
        desc = QLabel("Abre archivos individuales o añade una carpeta para que Aura Media encuentre tus videos, canciones e imágenes.")
        desc.setObjectName("Muted")
        desc.setWordWrap(True)
        actions = QHBoxLayout()
        add_folder = QPushButton("＋  Añadir carpeta")
        add_folder.setObjectName("Primary")
        open_media = QPushButton("Abrir archivos")
        actions.addWidget(add_folder)
        actions.addWidget(open_media)
        actions.addStretch(1)
        panel_layout.addWidget(welcome)
        panel_layout.addWidget(desc)
        panel_layout.addLayout(actions)
        layout.addWidget(panel)
        add_folder.clicked.connect(self.add_folder)
        open_media.clicked.connect(self.open_files)

        recent_title = QLabel("Añadidos recientemente")
        recent_title.setObjectName("SectionTitle")
        layout.addWidget(recent_title)
        self.recent_list = QListWidget()
        self.recent_list.setMaximumHeight(190)
        self.recent_list.itemDoubleClicked.connect(self._open_list_item)
        layout.addWidget(self.recent_list)
        layout.addStretch(1)
        return page

    def _stat_card(self, caption: str, value: str) -> tuple[QFrame, QLabel]:
        card = QFrame(objectName="StatCard")
        box = QVBoxLayout(card)
        box.setContentsMargins(18, 14, 18, 14)
        cap = QLabel(caption)
        cap.setObjectName("Muted")
        number = QLabel(value)
        number.setObjectName("BigNumber")
        box.addWidget(cap)
        box.addWidget(number)
        box.addStretch(1)
        return card, number

    def _make_library_page(self) -> QWidget:
        page, layout = self._page_container("Biblioteca", "Todos los archivos multimedia que has añadido.")
        row = QHBoxLayout()
        self.library_filter = QComboBox()
        self.library_filter.addItems(["Todo", "Videos", "Música", "Imágenes"])
        self.library_filter.setMaximumWidth(180)
        row.addWidget(self.library_filter)
        row.addStretch(1)
        add_folder = QPushButton("＋ Añadir carpeta")
        row.addWidget(add_folder)
        layout.addLayout(row)
        self.library_list = QListWidget()
        self.library_list.setViewMode(QListWidget.ViewMode.ListMode)
        self.library_list.itemDoubleClicked.connect(self._open_list_item)
        layout.addWidget(self.library_list, 1)
        add_folder.clicked.connect(self.add_folder)
        return page

    def _make_player_page(self) -> QWidget:
        page, layout = self._page_container("Reproductor", "Controles sencillos, reproducción fluida y lista de reproducción.")
        body = QHBoxLayout()
        body.setSpacing(16)

        left = QVBoxLayout()
        surface = QFrame(objectName="VideoSurface")
        surface_layout = QVBoxLayout(surface)
        surface_layout.setContentsMargins(0, 0, 0, 0)
        self.video_widget = QVideoWidget()
        self.video_widget.setMinimumHeight(280)
        self.video_widget.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        surface_layout.addWidget(self.video_widget)
        self.player.setVideoOutput(self.video_widget)
        left.addWidget(surface, 1)

        self.now_playing = QLabel("Nada en reproducción")
        self.now_playing.setObjectName("SectionTitle")
        self.now_playing.setWordWrap(True)
        left.addWidget(self.now_playing)

        self.position_slider = QSlider(Qt.Orientation.Horizontal)
        self.position_slider.setRange(0, 0)
        left.addWidget(self.position_slider)
        times = QHBoxLayout()
        self.elapsed_label = QLabel("00:00")
        self.elapsed_label.setObjectName("Muted")
        self.total_label = QLabel("00:00")
        self.total_label.setObjectName("Muted")
        times.addWidget(self.elapsed_label)
        times.addStretch(1)
        times.addWidget(self.total_label)
        left.addLayout(times)

        controls = QHBoxLayout()
        self.previous_button = QToolButton()
        self.previous_button.setText("|◀")
        self.play_button = QPushButton("▶")
        self.play_button.setFixedWidth(54)
        self.play_button.setObjectName("Primary")
        self.next_button = QToolButton()
        self.next_button.setText("▶|")
        self.mute_button = QToolButton()
        self.mute_button.setText("🔊")
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(75)
        self.volume_slider.setMaximumWidth(115)
        controls.addWidget(self.previous_button)
        controls.addWidget(self.play_button)
        controls.addWidget(self.next_button)
        controls.addStretch(1)
        controls.addWidget(self.mute_button)
        controls.addWidget(self.volume_slider)
        left.addLayout(controls)
        body.addLayout(left, 3)

        right_panel = QFrame(objectName="Panel")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(14, 14, 14, 14)
        playlist_title = QLabel("Lista de reproducción")
        playlist_title.setObjectName("SectionTitle")
        right_layout.addWidget(playlist_title)
        self.playlist = QListWidget()
        self.playlist.itemDoubleClicked.connect(self._open_list_item)
        right_layout.addWidget(self.playlist, 1)
        body.addWidget(right_panel, 1)
        layout.addLayout(body, 1)
        return page

    def _make_gallery_page(self) -> QWidget:
        page, layout = self._page_container("Galería", "Una vista visual de tus fotografías y videos.")
        self.gallery_info = QLabel("0 elementos")
        self.gallery_info.setObjectName("Muted")
        layout.addWidget(self.gallery_info)
        self.gallery_list = QListWidget()
        self.gallery_list.setViewMode(QListWidget.ViewMode.IconMode)
        self.gallery_list.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.gallery_list.setMovement(QListWidget.Movement.Static)
        self.gallery_list.setWrapping(True)
        self.gallery_list.setSpacing(14)
        self.gallery_list.setIconSize(QSize(160, 104))
        self.gallery_list.setGridSize(QSize(190, 155))
        self.gallery_list.itemDoubleClicked.connect(self._open_list_item)
        layout.addWidget(self.gallery_list, 1)
        return page

    def _make_settings_page(self) -> QWidget:
        page, layout = self._page_container("Ajustes", "Personaliza el aspecto y administra las carpetas de tu biblioteca.")
        panel = QFrame(objectName="Panel")
        box = QVBoxLayout(panel)
        box.setContentsMargins(20, 20, 20, 20)
        box.setSpacing(12)
        theme_row = QHBoxLayout()
        theme_label = QLabel("Tema de la aplicación")
        theme_label.setObjectName("SectionTitle")
        self.theme_combo = QComboBox()
        self.theme_combo.addItem("Oscuro", "dark")
        self.theme_combo.addItem("Claro", "light")
        current_index = 0 if self.current_theme != "light" else 1
        self.theme_combo.setCurrentIndex(current_index)
        theme_row.addWidget(theme_label)
        theme_row.addStretch(1)
        theme_row.addWidget(self.theme_combo)
        box.addLayout(theme_row)

        folder_row = QHBoxLayout()
        folder_title = QLabel("Carpetas de la biblioteca")
        folder_title.setObjectName("SectionTitle")
        self.folder_count = QLabel("0 carpetas")
        self.folder_count.setObjectName("Muted")
        folder_row.addWidget(folder_title)
        folder_row.addStretch(1)
        folder_row.addWidget(self.folder_count)
        box.addLayout(folder_row)
        self.folder_list = QListWidget()
        self.folder_list.setMaximumHeight(180)
        box.addWidget(self.folder_list)
        folder_actions = QHBoxLayout()
        add_folder = QPushButton("＋ Añadir carpeta")
        remove_folder = QPushButton("Quitar seleccionada")
        folder_actions.addWidget(add_folder)
        folder_actions.addWidget(remove_folder)
        folder_actions.addStretch(1)
        box.addLayout(folder_actions)
        add_folder.clicked.connect(self.add_folder)
        remove_folder.clicked.connect(self.remove_selected_folder)
        layout.addWidget(panel)

        about = QLabel(f"{APP_NAME}  ·  versión {APP_VERSION}\nAplicación de escritorio para Windows 10/11 de 64 bits.")
        about.setObjectName("Muted")
        layout.addWidget(about)
        layout.addStretch(1)
        return page

    def _connect_signals(self) -> None:
        for key, button in self.nav_buttons.items():
            button.clicked.connect(lambda checked=False, page=key: self._show_page(page))
        self.open_button.clicked.connect(self.open_files)
        self.search_box.textChanged.connect(self._apply_search)
        self.library_filter.currentIndexChanged.connect(self._refresh_lists)
        self.theme_combo.currentIndexChanged.connect(self._change_theme)
        self.play_button.clicked.connect(self.toggle_playback)
        self.position_slider.sliderPressed.connect(lambda: setattr(self, "is_seeking", True))
        self.position_slider.sliderReleased.connect(self._seek_from_slider)
        self.position_slider.sliderMoved.connect(self._preview_position)
        self.volume_slider.valueChanged.connect(lambda value: self.audio_output.setVolume(value / 100.0))
        self.audio_output.setVolume(0.75)
        self.mute_button.clicked.connect(self._toggle_mute)
        self.previous_button.clicked.connect(lambda: self._play_adjacent(-1))
        self.next_button.clicked.connect(lambda: self._play_adjacent(1))

    def _show_page(self, key: str) -> None:
        pages = {"home": 0, "library": 1, "player": 2, "gallery": 3, "settings": 4}
        hints = {
            "home": "Tu centro multimedia",
            "library": "Colección multimedia",
            "player": "Reproduce y controla tus archivos",
            "gallery": "Explora tus imágenes y videos",
            "settings": "Preferencias y carpetas",
        }
        self.pages.setCurrentIndex(pages[key])
        self.page_hint.setText(hints[key])
        for name, button in self.nav_buttons.items():
            button.setChecked(name == key)
        if key == "player":
            self.video_widget.update()

    def _apply_theme(self) -> None:
        self.setStyleSheet(LIGHT_STYLE if self.current_theme == "light" else DARK_STYLE)

    def _change_theme(self, _index: int) -> None:
        self.current_theme = str(self.theme_combo.currentData())
        self.settings.setValue("ui/theme", self.current_theme)
        self._apply_theme()

    def _saved_folders(self) -> list[str]:
        raw = self.settings.value("library/folders", [])
        if isinstance(raw, str):
            raw = [raw]
        return [str(p) for p in (raw or []) if p and os.path.isdir(str(p))]

    def _load_saved_folders(self) -> None:
        folders = self._saved_folders()
        self._update_folder_list(folders)
        # Saved folders are indexed on launch; do not scan the entire user profile.
        QTimer.singleShot(350, lambda: self._scan_saved_folders(folders))

    def _scan_saved_folders(self, folders: list[str]) -> None:
        for folder in folders:
            self._scan_folder(folder, refresh=False)
        self._refresh_lists()
        self._update_library_counts()

    def _save_folders(self, folders: list[str]) -> None:
        cleaned = list(dict.fromkeys(os.path.normpath(p) for p in folders if os.path.isdir(p)))
        self.settings.setValue("library/folders", cleaned)
        self._update_folder_list(cleaned)

    def _update_folder_list(self, folders: list[str]) -> None:
        if not hasattr(self, "folder_list"):
            return
        self.folder_list.clear()
        for folder in folders:
            self.folder_list.addItem(folder)
        self.folder_count.setText(f"{len(folders)} carpetas")

    def add_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Añadir carpeta a la biblioteca")
        if not folder:
            return
        folders = self._saved_folders()
        if folder not in folders:
            folders.append(folder)
            self._save_folders(folders)
        self.statusBar().showMessage(f"Explorando: {folder}", 2500)
        self._scan_folder(folder)

    def remove_selected_folder(self) -> None:
        item = self.folder_list.currentItem()
        if not item:
            return
        folder = item.text()
        folders = [p for p in self._saved_folders() if p != folder]
        self._save_folders(folders)
        # Existing indexed items are kept until the user clears the library.
        self.statusBar().showMessage("Carpeta eliminada de las ubicaciones guardadas.", 3000)

    def _scan_folder(self, folder: str, refresh: bool = True) -> None:
        added = 0
        try:
            for root, dirs, files in os.walk(folder):
                dirs[:] = [d for d in dirs if d not in {"$RECYCLE.BIN", "System Volume Information", ".git", "node_modules"}]
                for filename in files:
                    full_path = os.path.join(root, filename)
                    if full_path in self.entries:
                        continue
                    kind = media_kind(full_path)
                    if kind:
                        self.entries[full_path] = MediaEntry(full_path, kind)
                        added += 1
        except (PermissionError, OSError) as exc:
            self.statusBar().showMessage(f"No se pudo leer una parte de la carpeta: {exc}", 5000)
        if refresh:
            self._refresh_lists()
            self._update_library_counts()
            self.statusBar().showMessage(f"Se añadieron {added} elementos.", 4000)

    def open_files(self) -> None:
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Abrir archivos multimedia",
            "",
            "Multimedia (*.mp4 *.mkv *.avi *.mov *.wmv *.webm *.mp3 *.wav *.flac *.aac *.m4a *.ogg *.opus *.jpg *.jpeg *.png *.bmp *.gif *.webp *.tif *.tiff);;Todos los archivos (*.*)",
        )
        if not files:
            return
        for path in files:
            self._add_entry(path)
        self._refresh_lists()
        self._update_library_counts()
        first = files[0]
        if len(files) == 1:
            self.open_path(first)
        self.statusBar().showMessage(f"{len(files)} archivo(s) añadido(s).", 3000)

    def _add_entry(self, path: str) -> None:
        kind = media_kind(path)
        if kind and os.path.isfile(path):
            self.entries[path] = MediaEntry(path, kind)

    def open_path(self, path: str) -> None:
        self._add_entry(path)
        kind = media_kind(path)
        if not kind:
            QMessageBox.information(self, APP_NAME, "Este tipo de archivo todavía no está incluido en la biblioteca.")
            return
        self._refresh_lists()
        if kind == "image":
            self._show_page("gallery")
            viewer = ImageViewer(path, self)
            viewer.exec()
        else:
            self._play_path(path)

    def _refresh_lists(self) -> None:
        query = self.search_box.text().strip().lower() if hasattr(self, "search_box") else ""
        filter_value = self.library_filter.currentText() if hasattr(self, "library_filter") else "Todo"
        filtered: list[MediaEntry] = []
        filter_kind = {"Videos": "video", "Música": "audio", "Imágenes": "image"}.get(filter_value)
        for entry in sorted(self.entries.values(), key=lambda e: os.path.basename(e.path).lower()):
            name = os.path.basename(entry.path).lower()
            if query and query not in name:
                continue
            if filter_kind and entry.kind != filter_kind:
                continue
            filtered.append(entry)

        if hasattr(self, "library_list"):
            self.library_list.clear()
            for entry in filtered:
                icon = self._entry_icon(entry, QSize(34, 34))
                item = QListWidgetItem(icon, os.path.basename(entry.path))
                item.setToolTip(entry.path)
                item.setData(Qt.ItemDataRole.UserRole, entry.path)
                self.library_list.addItem(item)

        if hasattr(self, "gallery_list"):
            self.gallery_list.clear()
            gallery_entries = [e for e in filtered if e.kind in {"image", "video"}]
            for entry in gallery_entries:
                thumb = self._entry_icon(entry, QSize(160, 104))
                item = QListWidgetItem(thumb, os.path.basename(entry.path))
                item.setToolTip(entry.path)
                item.setData(Qt.ItemDataRole.UserRole, entry.path)
                item.setTextAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignBottom)
                self.gallery_list.addItem(item)
            self.gallery_info.setText(f"{len(gallery_entries)} elementos · Imágenes y videos")

        if hasattr(self, "playlist"):
            self.playlist.clear()
            for entry in sorted((e for e in self.entries.values() if e.kind in {"video", "audio"}), key=lambda e: os.path.basename(e.path).lower()):
                item = QListWidgetItem(("▶  " if entry.kind == "video" else "♫  ") + os.path.basename(entry.path))
                item.setToolTip(entry.path)
                item.setData(Qt.ItemDataRole.UserRole, entry.path)
                self.playlist.addItem(item)

        if hasattr(self, "recent_list"):
            self.recent_list.clear()
            recent = list(self.entries.values())[-8:][::-1]
            for entry in recent:
                item = QListWidgetItem(("▶  " if entry.kind != "image" else "▧  ") + os.path.basename(entry.path))
                item.setToolTip(entry.path)
                item.setData(Qt.ItemDataRole.UserRole, entry.path)
                self.recent_list.addItem(item)

    def _apply_search(self, _text: str) -> None:
        self._refresh_lists()

    def _entry_icon(self, entry: MediaEntry, size: QSize) -> QIcon:
        if entry.kind == "image":
            pix = QPixmap(entry.path)
            if not pix.isNull():
                return QIcon(pix.scaled(size, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        pix = QPixmap(size)
        pix.fill(QColor("#202b38" if self.current_theme != "light" else "#e7edf3"))
        painter = QPainter(pix)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(QColor("#54d6a1")))
        if entry.kind == "video":
            painter.drawRoundedRect(7, 7, size.width() - 14, size.height() - 14, 10, 10)
            painter.setBrush(QBrush(QColor("#10231b")))
            cx, cy = size.width() // 2, size.height() // 2
            painter.drawPolygon(QPolygon([
                QPoint(cx - 7, cy - 13), QPoint(cx - 7, cy + 13), QPoint(cx + 14, cy)
            ]))
        else:
            painter.drawRoundedRect(7, 7, size.width() - 14, size.height() - 14, 10, 10)
            painter.setPen(QColor("#10231b"))
            painter.setFont(QFont("Segoe UI", max(10, size.height() // 3), QFont.Weight.Bold))
            painter.drawText(pix.rect(), Qt.AlignmentFlag.AlignCenter, "♫")
        painter.end()
        return QIcon(pix)

    def _open_list_item(self, item: QListWidgetItem) -> None:
        path = item.data(Qt.ItemDataRole.UserRole)
        if path:
            self.open_path(str(path))

    def _play_path(self, path: str) -> None:
        self.current_path = path
        self.player.setSource(QUrl.fromLocalFile(path))
        self.now_playing.setText(Path(path).name)
        self._show_page("player")
        self.player.play()
        self.statusBar().showMessage(f"Reproduciendo: {Path(path).name}", 3000)

    def toggle_playback(self) -> None:
        if not self.current_path:
            candidates = [e for e in self.entries.values() if e.kind in {"video", "audio"}]
            if candidates:
                self._play_path(candidates[0].path)
            else:
                self.open_files()
            return
        if self.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.player.pause()
        else:
            self.player.play()

    def _on_playback_state_changed(self, state) -> None:
        self.play_button.setText("Ⅱ" if state == QMediaPlayer.PlaybackState.PlayingState else "▶")

    def _on_duration_changed(self, duration: int) -> None:
        self.duration = duration
        self.position_slider.setRange(0, max(0, duration))
        self.total_label.setText(format_time(duration))

    def _on_position_changed(self, position: int) -> None:
        if not self.is_seeking:
            self.position_slider.setValue(position)
        self.elapsed_label.setText(format_time(position))

    def _preview_position(self, position: int) -> None:
        self.elapsed_label.setText(format_time(position))

    def _seek_from_slider(self) -> None:
        self.player.setPosition(self.position_slider.value())
        self.is_seeking = False

    def _toggle_mute(self) -> None:
        muted = not self.audio_output.isMuted()
        self.audio_output.setMuted(muted)
        self.mute_button.setText("🔇" if muted else "🔊")

    def _play_adjacent(self, direction: int) -> None:
        items = [e.path for e in sorted(self.entries.values(), key=lambda e: os.path.basename(e.path).lower()) if e.kind in {"video", "audio"}]
        if not items:
            return
        if self.current_path not in items:
            self._play_path(items[0])
            return
        index = items.index(self.current_path) + direction
        if 0 <= index < len(items):
            self._play_path(items[index])

    def _on_player_error(self, error, error_string: str) -> None:
        if error != QMediaPlayer.Error.NoError:
            self.statusBar().showMessage(f"No se pudo reproducir el archivo: {error_string}", 7000)

    def _update_library_counts(self) -> None:
        counts = {"video": 0, "audio": 0, "image": 0}
        for entry in self.entries.values():
            counts[entry.kind] += 1
        if hasattr(self, "video_count"):
            self.video_count[1].setText(str(counts["video"]))
            self.audio_count[1].setText(str(counts["audio"]))
            self.image_count[1].setText(str(counts["image"]))

    def closeEvent(self, event) -> None:  # noqa: N802
        self.settings.setValue("window/geometry", self.saveGeometry())
        self.player.stop()
        super().closeEvent(event)


def main() -> int:
    # Qt 6 handles high-DPI scaling automatically; the layout adapts to the available screen.
    QApplication.setOrganizationName(APP_ORG)
    QApplication.setApplicationName(APP_NAME)
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    startup_file = None
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        startup_file = os.path.abspath(sys.argv[1])
    window = MainWindow(startup_file=startup_file)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
