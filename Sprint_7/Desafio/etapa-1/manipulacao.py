import pandas as pd

# Carregar os dados dos CSVs
movies_df = pd.read_csv('movies.csv', delimiter='|')
series_df = pd.read_csv('series.csv', delimiter='|')

# Definir função para filtrar por gêneros "Drama" e "Romance"
def filter_by_genre(df):
    return df[df['genero'].str.contains('Drama,Romance', case=False, na=False)]

# Aplicar o filtro de gêneros nas tabelas
filtered_movies = filter_by_genre(movies_df)
filtered_series = filter_by_genre(series_df)

# Converter a coluna 'anoLancamento' para numérico, ignorando valores não numéricos
movies_df['anoLancamento'] = pd.to_numeric(movies_df['anoLancamento'], errors='coerce')
series_df['anoLancamento'] = pd.to_numeric(series_df['anoLancamento'], errors='coerce')

# Remover duplicatas mantendo apenas uma linha por 'id'
unique_movies = movies_df[
    (movies_df['genero'] == 'Drama,Romance') & (movies_df['anoLancamento'] >= 2020)
].drop_duplicates(subset='id')

unique_series = series_df[
    (series_df['genero'] == 'Drama,Romance') & (series_df['anoLancamento'] >= 2020)
].drop_duplicates(subset='id')

# Salvar os resultados filtrados em novos arquivos CSV
unique_movies.to_csv('movies_filtrado2.csv', index=False)
unique_series.to_csv('series_filtrado2.csv', index=False)

# Exibir o resultado das primeiras linhas para verificação
print("Filmes únicos de Drama/Romance:")
print(unique_movies.head())

print("\nSéries únicas de Drama/Romance:")
print(unique_series.head())
