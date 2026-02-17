import asyncio
import cloudcracker.plugins.aws as aws_plugins
import cloudcracker.plugins.azure as azure_plugins
import cloudcracker.plugins.gcp as gcp_plugins

from cloudcracker.core.plugin_loader import PluginLoader
from cloudcracker.reporting.report_generator import ReportGenerator


class CloudCrackerEngine:

    def __init__(self, config):

        self.config = config
        self.results = {}

        loader = PluginLoader()

        self.aws_plugins = loader.load_plugins_from(aws_plugins)
        self.azure_plugins = loader.load_plugins_from(azure_plugins)
        self.gcp_plugins = loader.load_plugins_from(gcp_plugins)

    async def run_plugins(self, plugins):

        results = {}

        for name, plugin in plugins.items():

            try:

                results[name] = await plugin(self.config)

            except Exception as e:

                results[name] = {"error": str(e)}

        return results

    async def run_all(self):

        aws = self.run_plugins(self.aws_plugins)
        azure = self.run_plugins(self.azure_plugins)
        gcp = self.run_plugins(self.gcp_plugins)

        self.results["aws"], self.results["azure"], self.results["gcp"] = await asyncio.gather(
            aws, azure, gcp
        )

        return self.results

    async def generate_report(self, format="json"):

        generator = ReportGenerator(self.results)
        return generator.generate(format)
