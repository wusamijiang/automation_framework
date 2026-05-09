import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from common.config_loader import get_env_config
from common.logger import get_logger
from ui.driver.driver_factory import DriverFactory

try:
    import allure
except ImportError:  # pragma: no cover
    allure = None


def before_all(context):
    context.app_config = get_env_config()
    context.logger = get_logger("behave")


def before_scenario(context, scenario):
    context.logger.info("Start scenario: %s", scenario.name)
    context.driver = DriverFactory.create_driver(context.app_config)


def after_step(context, step):
    if step.status == "failed" and allure:
        screenshot = context.driver.get_screenshot_as_png()
        allure.attach(screenshot, name="failed_step", attachment_type=allure.attachment_type.PNG)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
    context.logger.info("End scenario: %s", scenario.name)
