
import sys
import os
import logging
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
import atexit

# Add the parent directory to the Python path to allow importing main
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from main import main

# Configure logging for the scheduler
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - [%(name)s] - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize scheduler
scheduler = BackgroundScheduler()

def run_social_media_agent():
    """
    Runs the social media agent.
    This function is called on a scheduled basis.
    """
    logger.info("=" * 80)
    logger.info(f"Scheduler: Starting scheduled social media agent run at {datetime.now()}")
    logger.info("=" * 80)
    try:
        main()
        logger.info("Scheduler: Daily social media agent run completed successfully.")
    except Exception as e:
        logger.error(f"Scheduler: Error during social media agent run: {type(e).__name__} - {str(e)}", exc_info=True)
    logger.info("=" * 80)

def start_scheduler(interval_hours: int = 24):
    """
    Start the scheduler with the specified interval.

    Args:
        interval_hours: Interval in hours between runs (default: 24 for daily)
    """
    logger.info(f"Starting scheduler with {interval_hours} hour interval...")

    try:
        # Schedule the job to run every N hours
        scheduler.add_job(
            run_social_media_agent,
            'interval',
            hours=interval_hours,
            id='social_media_agent_job',
            name='AI Social Media Agent',
            max_instances=1  # Ensure only one instance runs at a time
        )

        # Start the scheduler
        scheduler.start()
        logger.info(f"✓ Scheduler started successfully. Next run scheduled in {interval_hours} hours.")

        # Register exit handler to shut down scheduler gracefully
        atexit.register(shutdown_scheduler)

    except Exception as e:
        logger.error(f"Error starting scheduler: {type(e).__name__} - {str(e)}", exc_info=True)
        raise

def shutdown_scheduler():
    """
    Gracefully shut down the scheduler.
    """
    logger.info("Shutting down scheduler...")
    try:
        if scheduler.running:
            scheduler.shutdown(wait=True)
            logger.info("✓ Scheduler shut down successfully.")
    except Exception as e:
        logger.error(f"Error shutting down scheduler: {type(e).__name__} - {str(e)}", exc_info=True)

if __name__ == "__main__":
    logger.info("AI Social Media Agent Scheduler Started")
    logger.info("=" * 80)

    # Start scheduler with 24-hour interval (daily)
    # Change interval_hours parameter to run at different frequencies:
    # - 1 for hourly
    # - 6 for every 6 hours
    # - 24 for daily (default)
    try:
        start_scheduler(interval_hours=24)

        # Keep the scheduler running
        logger.info("Scheduler is running. Press Ctrl+C to stop.")
        while True:
            pass

    except KeyboardInterrupt:
        logger.info("Received interrupt signal. Shutting down...")
        shutdown_scheduler()
    except Exception as e:
        logger.error(f"Fatal error in scheduler: {type(e).__name__} - {str(e)}", exc_info=True)
        shutdown_scheduler()
        sys.exit(1)
