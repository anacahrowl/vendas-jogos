"""
Script de Limpeza de Dados
Processa os dados brutos e remove problemas
"""

import pandas as pd
import numpy as np
from datetime import datetime

def limpar_dados_kaggle(df):
    """Limpa o dataset do Kaggle (vendas de jogos)"""
    print("Limpando dados do Kaggle...")
    
    # 1. Remove linhas com valores faltantes importantes
    print(f"  Linhas antes: {len(df)}")
    df = df.dropna(subset=['Name', 'Platform', 'Year'])
    print(f"  Linhas depois de remover valores faltantes: {len(df)}")
    
    # 2. Remove duplicatas
    duplicatas_antes = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"  Duplicatas removidas: {duplicatas_antes}")
    
    # 3. Converte o ano para inteiro
    df['Year'] = df['Year'].astype(int)
    
    # 4. Preenche vendas faltantes com 0
    colunas_vendas = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales']
    df[colunas_vendas] = df[colunas_vendas].fillna(0)
    
    # 5. Padroniza nomes de plataformas
    df['Platform'] = df['Platform'].str.upper().str.strip()
    
    # 6. Padroniza gêneros
    df['Genre'] = df['Genre'].str.title().str.strip()
    
    # 7. Remove anos impossíveis (antes de 1980 ou no futuro)
    ano_atual = datetime.now().year
    df = df[(df['Year'] >= 1980) & (df['Year'] <= ano_atual)]
    
    print(f"  ✓ Dados limpos: {len(df)} linhas finais")
    return df

def limpar_dados_api(df):
    """Limpa os dados coletados da API"""
    print("\nLimpando dados da API...")
    
    # 1. Remove linhas sem data de lançamento
    print(f"  Linhas antes: {len(df)}")
    df = df.dropna(subset=['data_lancamento'])
    print(f"  Linhas depois de remover sem data: {len(df)}")
    
    # 2. Converte data de lançamento para datetime
    df['data_lancamento'] = pd.to_datetime(df['data_lancamento'])
    
    # 3. Extrai o ano
    df['ano'] = df['data_lancamento'].dt.year
    
    # 4. Remove duplicatas
    duplicatas_antes = df.duplicated(subset=['nome']).sum()
    df = df.drop_duplicates(subset=['nome'])
    print(f"  Duplicatas removidas: {duplicatas_antes}")
    
    # 5. Preenche valores faltantes
    df['metacritic'] = df['metacritic'].fillna(0)
    df['rating'] = df['rating'].fillna(0)
    df['playtime_media'] = df['playtime_media'].fillna(0)
    
    # 6. Padroniza strings
    df['nome'] = df['nome'].str.strip()
    df['generos'] = df['generos'].str.strip()
    df['plataforma'] = df['plataforma'].str.upper()
    
    # 7. Remove jogos sem gênero
    df = df[df['generos'] != '']
    
    print(f"  ✓ Dados limpos: {len(df)} linhas finais")
    return df

def criar_dataset_unificado(df_kaggle, df_api):
    """Combina os dois datasets em um formato comum"""
    print("\nCriando dataset unificado...")
    
    # Seleciona colunas relevantes do Kaggle
    kaggle_processado = df_kaggle[[
        'Name', 'Platform', 'Year', 'Genre', 'Global_Sales'
    ]].copy()
    kaggle_processado.columns = ['nome', 'plataforma', 'ano', 'genero', 'vendas_globais']
    kaggle_processado['fonte'] = 'kaggle'
    
    # Seleciona colunas relevantes da API
    api_processado = df_api[[
        'nome', 'plataforma', 'ano', 'generos', 'rating', 'metacritic'
    ]].copy()
    api_processado['fonte'] = 'api'
    
    print(f"  ✓ Dataset unificado pronto")
    return kaggle_processado, api_processado

def gerar_relatorio(df_kaggle, df_api):
    """Gera um relatório sobre a limpeza"""
    print("\n" + "="*60)
    print("RELATÓRIO DE LIMPEZA DE DADOS")
    print("="*60)
    
    print("\n📊 DATASET KAGGLE:")
    print(f"  Total de jogos: {len(df_kaggle)}")
    print(f"  Período: {df_kaggle['Year'].min()} - {df_kaggle['Year'].max()}")
    print(f"  Plataformas únicas: {df_kaggle['Platform'].nunique()}")
    print(f"  Gêneros únicos: {df_kaggle['Genre'].nunique()}")
    
    print("\n📊 DATASET API:")
    print(f"  Total de jogos: {len(df_api)}")
    print(f"  Período: {df_api['ano'].min()} - {df_api['ano'].max()}")
    print(f"  Plataformas: {df_api['plataforma'].unique()}")
    print(f"  Rating médio: {df_api['rating'].mean():.2f}")
    
    print("\n" + "="*60)

def main():
    """Função principal que executa toda a limpeza"""
    print("="*60)
    print("PROCESSO DE LIMPEZA DE DADOS")
    print("="*60)
    print()
    
    try:
        # Carrega dados do Kaggle
        print("Carregando dados do Kaggle...")
        df_kaggle = pd.read_csv('data/raw/vgsales.csv')
        print(f"✓ {len(df_kaggle)} linhas carregadas")
        
        # Carrega dados da API
        print("\nCarregando dados da API...")
        df_api = pd.read_csv('data/raw/jogos_api.csv')
        print(f"✓ {len(df_api)} linhas carregadas")
        
        # Limpa os datasets
        print("\n" + "-"*60)
        df_kaggle_limpo = limpar_dados_kaggle(df_kaggle)
        df_api_limpo = limpar_dados_api(df_api)
        print("-"*60)
        
        # Cria datasets unificados
        kaggle_processado, api_processado = criar_dataset_unificado(
            df_kaggle_limpo, df_api_limpo
        )
        
        # Salva os dados limpos
        print("\nSalvando dados limpos...")
        df_kaggle_limpo.to_csv('data/processed/kaggle_limpo.csv', index=False)
        print("  ✓ kaggle_limpo.csv salvo")
        
        df_api_limpo.to_csv('data/processed/api_limpo.csv', index=False)
        print("  ✓ api_limpo.csv salvo")
        
        kaggle_processado.to_csv('data/processed/kaggle_processado.csv', index=False)
        print("  ✓ kaggle_processado.csv salvo")
        
        api_processado.to_csv('data/processed/api_processado.csv', index=False)
        print("  ✓ api_processado.csv salvo")
        
        # Gera relatório
        gerar_relatorio(df_kaggle_limpo, df_api_limpo)
        
        print("\n✓ LIMPEZA CONCLUÍDA COM SUCESSO!")
        
    except FileNotFoundError as e:
        print(f"\n❌ ERRO: Arquivo não encontrado - {e}")
        print("Certifique-se de ter executado o script de coleta primeiro.")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")

if __name__ == "__main__":
    main()