from cloudcracker.reporting.report_generator import ReportGenerator


class Report:

    def __init__(self, results):

        self.generator = ReportGenerator(results)

    def save(self, format="json"):

        return self.generator.generate(format)
