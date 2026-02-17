import click
import asyncio
from cloudcracker.core.engine import CloudCrackerEngine


@click.command()
@click.option("--config", help="config file")
@click.option("--report-format", default="json")
def main(config, report_format):

    engine = CloudCrackerEngine({})

    asyncio.run(engine.run_all())

    report = asyncio.run(engine.generate_report(report_format))

    print("Report saved:", report)
