# Smart Shipping Intelligence

This academic project uses n8n and a local Ollama model to answer shipping questions and classify customer feedback. The Power BI materials support analysis of complaint rates, delivery delays, and priority. The dataset contains 120 synthetic feedback records. The Python examples in this repository provide a separate shipment-tracking exercise.

## Run the shipping demo

1. Follow `README_START_HERE_AR.md` for the Windows and Docker setup. Use `01_n8n_Shipping_AI_Agent.json` for the shipping chat workflow.
2. Import the complaint classifier for your Ollama setup. Use `02_n8n_Complaint_Classifier_DOCKER.json` when Ollama runs in the project’s Docker network. Execute the workflow to classify five example complaints.
3. Inspect the output of **Validate and Format AI Output**. Each result includes a feedback ID, category, priority, and recommendation. Review any row marked `PARSE_REVIEW_REQUIRED`.

## Bring the results into Power BI

1. Open `Shipping_PowerBI_Data.xlsx` and use the `AI_Results` sheet for reviewed classifier output. Copy values by matching column headers. Replace an earlier result for the same feedback ID if you want a single current classification.
2. In Power BI Desktop, import the shipping table and the AI results from the saved workbook. Match results to shipping records using `FeedbackID`. Keep shipping records without a model result when calculating totals for the full sample.
3. Use the table name `ShippingData` for the supplied measures. Add the measures from `PowerBI_Measures.dax` individually. Refresh the report after updating the workbook.

The reference labels come from rules. Model-generated labels come from running the classifier. The workbook handoff is manual. The repository includes source data, measures, and a theme for building the Power BI report. Open `Shipping_Demo_Dashboard.html` for the standalone dashboard preview.
