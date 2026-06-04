class DashboardPage:

    def __init__(
        self,
        page
    ):

        self.page = page

    def verify_dashboard_loaded(
        self
    ):

        assert (
            "dashboard"
            in self.page.url.lower()
        )