// Power Query (M) — Subscriptions Transformation
let
    Source = Csv.Document(
        File.Contents("data/fact_subscriptions.csv"),
        [Delimiter = ",", Columns = 6, Encoding = 65001, QuoteStyle = QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    TypedTable = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"snapshot_date", type date},
            {"account_id", type text},
            {"status", type text},
            {"mrr_usd", Currency.Type},
            {"expansion_mrr", Currency.Type},
            {"contraction_mrr", Currency.Type}
        }
    )
in
    TypedTable
