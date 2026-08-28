using CSV, DataFrames, SQLite, DBInterface

db = SQLite.DB("analytics.sqlite")
chunks = CSV.Chunks("titanic.csv")

DBInterface.transaction(db) do 
    for (i, chunk) in enumerate(chunks)
        df = DataFrame(chunk)
        println(df)
        # filtern oder ändern
        df_filtered = filter(row -> !ismissing(row.Age) && row.Age > 30, df)

        isempty(df_filtered) && continue

        SQLite.load!(df_filtered, db, "filtered_passangers")
    end
end