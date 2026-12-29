import logging
import os

from dotenv import load_dotenv

from zoneramaapi.client import ZoneramaClient

logger = logging.getLogger(__name__)


def main():
    load_dotenv()

    username = os.getenv("ZONERAMA_USERNAME")
    password = os.getenv("ZONERAMA_PASSWORD")

    assert username is not None, "ZONERAMA_USERNAME environment variable is not set"
    assert password is not None, "ZONERAMA_PASSWORD environment variable is not set"

    with ZoneramaClient() as client:
        logger.info(f"Logging in as {username}")

        if not client.login(username, password):
            logger.error("Login failed")
            return

        assert client.logged_in_as is not None

        tabs = client.get_tabs(client.logged_in_as)

        if not tabs:
            logger.warning("No tabs found")
            return

        logger.info(f"Found {len(tabs)} tabs")

        for tab in tabs:
            logger.info(
                f"Tab {tab.id} | name: {tab.name} | changed at: {tab.changed_at}"
            )

            albums = client.get_albums_in_tab(tab.id)

            if not albums:
                logger.warning(f"No albums found in tab {tab.id}")
                continue

            for album in albums:
                logger.info(
                    f"Album {album.id} | name: {album.name} | changed at: {album.changed_at}"
                )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
