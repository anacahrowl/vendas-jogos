"""
Script de Análise Exploratória de Dados (EDA)
Gera gráficos e estatísticas sobre os dados
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Configurações de visualização
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Criar pasta para salvar gráficos
Path('outputs/graphs').mkdir(parents=True, exist_ok=True)

def carregar_dados():
    """Carrega os dados limpos"""
    print("Carregando dados...")
    
    try:
        df_kaggle = pd.read_csv('data/processed/kaggle_limpo.csv')
        df_api = pd.read_csv('data/processed/api_limpo.csv')
        print(f"✓ Dados carregados: {len(df_kaggle)} jogos (Kaggle), {len(df_api)} jogos (API)")
        return df_kaggle, df_api
    except FileNotFoundError:
        print("❌ ERRO: Arquivos não encontrados. Execute o script de limpeza primeiro.")
        return None, None

def analise_plataformas(df):
    """Analisa vendas por plataforma"""
    print("\n📊 Análise 1: Vendas por Plataforma")
    
    # Agrupa vendas por plataforma
    vendas_plataforma = df.groupby('Platform')['Global_Sales'].sum().sort_values(ascending=False)
    
    # Top 10 plataformas
    top10 = vendas_plataforma.head(10)
    
    print(f"\nTop 10 Plataformas (milhões de cópias):")
    for i, (plataforma, vendas) in enumerate(top10.items(), 1):
        print(f"  {i}. {plataforma}: {vendas:.2f}M")
    
    # Gráfico
    plt.figure(figsize=(12, 6))
    top10.plot(kind='bar', color='steelblue')
    plt.title('Top 10 Plataformas por Vendas Globais', fontsize=16, fontweight='bold')
    plt.xlabel('Plataforma', fontsize=12)
    plt.ylabel('Vendas Globais (milhões)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('outputs/graphs/vendas_por_plataforma.png', dpi=300)
    print("  ✓ Gráfico salvo: vendas_por_plataforma.png")
    plt.close()
    
    return vendas_plataforma

def analise_generos(df):
    """Analisa vendas por gênero"""
    print("\n📊 Análise 2: Vendas por Gênero")
    
    # Agrupa vendas por gênero
    vendas_genero = df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)
    
    print(f"\nVendas por Gênero (milhões de cópias):")
    for i, (genero, vendas) in enumerate(vendas_genero.items(), 1):
        print(f"  {i}. {genero}: {vendas:.2f}M")
    
    # Gráfico
    plt.figure(figsize=(12, 6))
    vendas_genero.plot(kind='barh', color='coral')
    plt.title('Vendas por Gênero de Jogo', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas Globais (milhões)', fontsize=12)
    plt.ylabel('Gênero', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/graphs/vendas_por_genero.png', dpi=300)
    print("  ✓ Gráfico salvo: vendas_por_genero.png")
    plt.close()
    
    return vendas_genero

def analise_temporal(df):
    """Analisa evolução das vendas ao longo do tempo"""
    print("\n📊 Análise 3: Evolução Temporal das Vendas")
    
    # Vendas por ano
    vendas_ano = df.groupby('Year')['Global_Sales'].sum()
    
    print(f"\nPeríodo analisado: {int(vendas_ano.index.min())} - {int(vendas_ano.index.max())}")
    print(f"Pico de vendas: {int(vendas_ano.idxmax())} com {vendas_ano.max():.2f}M de cópias")
    
    # Gráfico
    plt.figure(figsize=(14, 6))
    vendas_ano.plot(kind='line', marker='o', color='green', linewidth=2)
    plt.title('Evolução das Vendas de Jogos ao Longo dos Anos', fontsize=16, fontweight='bold')
    plt.xlabel('Ano', fontsize=12)
    plt.ylabel('Vendas Globais (milhões)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/graphs/evolucao_temporal.png', dpi=300)
    print("  ✓ Gráfico salvo: evolucao_temporal.png")
    plt.close()
    
    return vendas_ano

def analise_top_jogos(df):
    """Identifica os jogos mais vendidos"""
    print("\n📊 Análise 4: Top 20 Jogos Mais Vendidos")
    
    # Top 20 jogos
    top20 = df.nlargest(20, 'Global_Sales')[['Name', 'Platform', 'Year', 'Genre', 'Global_Sales']]
    
    print(f"\nTop 20 Jogos de Todos os Tempos:")
    for i, row in enumerate(top20.itertuples(), 1):
        print(f"  {i}. {row.Name} ({row.Platform}, {int(row.Year)}) - {row.Global_Sales:.2f}M")
    
    # Gráfico
    plt.figure(figsize=(12, 8))
    top20_plot = top20.set_index('Name')['Global_Sales'].sort_values()
    top20_plot.plot(kind='barh', color='purple')
    plt.title('Top 20 Jogos Mais Vendidos', fontsize=16, fontweight='bold')
    plt.xlabel('Vendas Globais (milhões)', fontsize=12)
    plt.ylabel('Jogo', fontsize=10)
    plt.tight_layout()
    plt.savefig('outputs/graphs/top20_jogos.png', dpi=300)
    print("  ✓ Gráfico salvo: top20_jogos.png")
    plt.close()
    
    return top20

def analise_regional(df):
    """Analisa vendas por região"""
    print("\n📊 Análise 5: Vendas por Região")
    
    # Total de vendas por região
    vendas_regionais = {
        'América do Norte': df['NA_Sales'].sum(),
        'Europa': df['EU_Sales'].sum(),
        'Japão': df['JP_Sales'].sum(),
        'Outros': df['Other_Sales'].sum()
    }
    
    print(f"\nVendas por Região (milhões de cópias):")
    for regiao, vendas in vendas_regionais.items():
        percentual = (vendas / df['Global_Sales'].sum()) * 100
        print(f"  {regiao}: {vendas:.2f}M ({percentual:.1f}%)")
    
    # Gráfico de pizza
    plt.figure(figsize=(10, 8))
    plt.pie(vendas_regionais.values(), 
            labels=vendas_regionais.keys(),
            autopct='%1.1f%%',
            startangle=90,
            colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
    plt.title('Distribuição de Vendas por Região', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/graphs/vendas_regionais.png', dpi=300)
    print("  ✓ Gráfico salvo: vendas_regionais.png")
    plt.close()
    
    return vendas_regionais

def analise_api_ratings(df_api):
    """Analisa ratings dos jogos da API"""
    print("\n📊 Análise 6: Análise de Ratings (Dados API)")
    
    # Estatísticas de rating
    print(f"\nEstatísticas de Rating:")
    print(f"  Média: {df_api['rating'].mean():.2f}")
    print(f"  Mediana: {df_api['rating'].median():.2f}")
    print(f"  Maior rating: {df_api['rating'].max():.2f}")
    print(f"  Menor rating: {df_api['rating'].min():.2f}")
    
    # Top 10 jogos por rating
    top_rated = df_api.nlargest(10, 'rating')[['nome', 'plataforma', 'rating', 'metacritic']]
    print(f"\nTop 10 Jogos por Rating:")
    for i, row in enumerate(top_rated.itertuples(), 1):
        print(f"  {i}. {row.nome} ({row.plataforma}) - Rating: {row.rating:.2f}")
    
    # Gráfico - Distribuição de ratings
    plt.figure(figsize=(12, 6))
    plt.hist(df_api['rating'], bins=20, color='skyblue', edgecolor='black')
    plt.title('Distribuição de Ratings dos Jogos', fontsize=16, fontweight='bold')
    plt.xlabel('Rating', fontsize=12)
    plt.ylabel('Frequência', fontsize=12)
    plt.axvline(df_api['rating'].mean(), color='red', linestyle='--', label=f'Média: {df_api["rating"].mean():.2f}')
    plt.legend()
    plt.tight_layout()
    plt.savefig('outputs/graphs/distribuicao_ratings.png', dpi=300)
    print("  ✓ Gráfico salvo: distribuicao_ratings.png")
    plt.close()

def gerar_relatorio_final():
    """Gera um relatório consolidado em texto"""
    print("\n" + "="*60)
    print("GERANDO RELATÓRIO FINAL")
    print("="*60)
    
    # Cria arquivo de relatório
    with open('outputs/relatorio_analise.txt', 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("RELATÓRIO DE ANÁLISE EXPLORATÓRIA DE DADOS\n")
        f.write("Projeto: Análise de Vendas de Jogos\n")
        f.write("="*60 + "\n\n")
        
        f.write("Este relatório contém as principais descobertas da análise.\n\n")
        f.write("GRÁFICOS GERADOS:\n")
        f.write("1. vendas_por_plataforma.png\n")
        f.write("2. vendas_por_genero.png\n")
        f.write("3. evolucao_temporal.png\n")
        f.write("4. top20_jogos.png\n")
        f.write("5. vendas_regionais.png\n")
        f.write("6. distribuicao_ratings.png\n")
        f.write("\n" + "="*60 + "\n")
    
    print("  ✓ Relatório salvo: relatorio_analise.txt")

def main():
    """Função principal que executa todas as análises"""
    print("="*60)
    print("ANÁLISE EXPLORATÓRIA DE DADOS (EDA)")
    print("="*60)
    
    # Carrega dados
    df_kaggle, df_api = carregar_dados()
    if df_kaggle is None:
        return
    
    # Executa análises
    print("\n" + "-"*60)
    analise_plataformas(df_kaggle)
    analise_generos(df_kaggle)
    analise_temporal(df_kaggle)
    analise_top_jogos(df_kaggle)
    analise_regional(df_kaggle)
    
    if df_api is not None:
        analise_api_ratings(df_api)
    
    print("-"*60)
    
    # Gera relatório
    gerar_relatorio_final()
    
    print("\n" + "="*60)
    print("✓ ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("✓ Todos os gráficos foram salvos em: outputs/graphs/")
    print("="*60)

if __name__ == "__main__":
    main()