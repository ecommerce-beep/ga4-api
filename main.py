from fastapi import FastAPI
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest

app = FastAPI()

client = BetaAnalyticsDataClient.from_service_account_file("key.json")

PROPERTY_ID = "526415611"

@app.get("/ga4/funnel")
def get_data():
    request = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        dimensions=[{"name": "date"}],
        metrics=[
            {"name": "sessions"},
            {"name": "addToCarts"},
            {"name": "checkouts"},
            {"name": "purchases"},
        ],
        date_ranges=[{"start_date": "7daysAgo", "end_date": "today"}],
    )

    response = client.run_report(request)

    data = []
    for row in response.rows:
        data.append({
            "date": row.dimension_values[0].value,
            "sessions": row.metric_values[0].value,
            "add_to_cart": row.metric_values[1].value,
            "checkout": row.metric_values[2].value,
            "purchases": row.metric_values[3].value,
        })

    return data
