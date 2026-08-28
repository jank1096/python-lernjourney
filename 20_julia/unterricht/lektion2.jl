using DataFrames, CSV, Statistics, Arrow

df = DataFrame(
    Name = ["Alex","Halina","Jan","Sagar"],
    Age = [38,35,32,41],
    City = ["DUS","CGN","DUS","CGN"]
)

println(df)

CSV.write("data.csv",df)

df_read = CSV.read("data.csv",DataFrame)
println(df_read)

println(filter(row -> row.Age >34,df))

println(select(df, :Name,:Age))

println(df[:, [:Name,:City]])

transform!(df, :Age => (x -> x.+ 1) => :Age_Next_Year)

println(df)

combine(groupby(df, :City), :Age => mean => :AvgAge)

chunks = CSV.Chunks("titanic.csv",ntasks=4)

for chunk in chunks
    df_chunk=DataFrame(chunk)
    println(df_chunk)
end


# for row in CSV.Rows("titanic.csv", reusebuffer=true)
#     if row.Age != "NA" && parse(Int, row.Age) > 30
#         # Änderung einfügen!!!
#     end
# end

df_titanic = CSV.read("titanic.csv", DataFrame; select=[:Sex, :Age])

println(df_titanic)



function process_csv_to_arrow(input_csv, output_arrow)
    # code

    chunks = CSV.Chunks(input_csv)

    df_chunks = (DataFrame(chunk) for chunk in chunks)
    Arrow.write(output_arrow,df_chunks)

end

process_csv_to_arrow("titanic.csv","output.arrow")

