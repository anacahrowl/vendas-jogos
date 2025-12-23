"""
Script de Previsão de Vendas com Prophet
Usa Machine Learning para prever vendas futuras
"""

import pandas as pd
import matplotlib.pyplot as plt
from prophet import Prophet
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Criar pasta para outputs
Path('outputs/forecasts').mkdir(parents=True, exist_ok=True)

def preparar_dados_prophet(df):
    """
    Prepara os dados no formato que o Prophet precisa
    Prophet exige duas colunas: 'ds' (data) e 'y' (valor a prever)
    """
    print("Preparando dados para previsão...")
    
    # Agrupa vendas por ano
    vendas_anuais = df.groupby('Year')['Global_Sales'].sum().reset_index()
    
    # Renomeia colunas para o formato do Prophet
    vendas_anuais.columns = ['ds', 'y']
    
    # Converte ano para data (01/01 de cada ano)
    vendas_anuais['ds'] = pd.to_datetime(vendas_anuais['ds'].astype(str) + '-01-01')
    
    print(f"  ✓ Dados preparados: {len(vendas_anuais)} anos de histórico")
    print(f"  Período: {vendas_anuais['ds'].dt.year.min()} - {vendas_anuais['ds'].dt.year.max()}")
    
    return vendas_anuais

def treinar_modelo(df_prophet):
    """Treina o modelo Prophet"""
    print("\nTreinando modelo de previsão...")
    
    # Cria o modelo
    # changepoint_prior_scale controla a flexibilidade do modelo
    # Valores maiores = modelo mais flexível e reage mais a mudanças
    modelo = Prophet(
        changepoint_prior_scale=0.15,
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False
    )
    
    # Treina o modelo com os dados históricos
    modelo.fit(df_prophet)
    
    print("  ✓ Modelo treinado com sucesso!")
    
    return modelo

def fazer_previsao(modelo, periodos_futuros=5):
    """
    Faz previsões para o futuro
    
    Parâmetros:
    - periodos_futuros: quantos anos prever para frente
    """
    print(f"\nGerando previsões para os próximos {periodos_futuros} anos...")
    
    # Cria dataframe com datas futuras
    futuro = modelo.make_future_dataframe(periods=periodos_futuros, freq='YS')
    
    # Faz as previsões
    previsao = modelo.predict(futuro)
    
    print("  ✓ Previsões geradas!")
    
    return previsao

def visualizar_previsao(modelo, previsao, df_original):
    """Cria gráfico da previsão"""
    print("\nGerando visualizações...")
    
    # Gráfico 1: Previsão completa
    fig1 = modelo.plot(previsao, xlabel='Ano', ylabel='Vendas Globais (milhões)')
    plt.title('Previsão de Vendas de Jogos (2020-2025)', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/forecasts/previsao_vendas.png', dpi=300)
    print("  ✓ Gráfico salvo: previsao_vendas.png")
    plt.close()
    
    # Gráfico 2: Componentes da previsão
    fig2 = modelo.plot_components(previsao)
    plt.tight_layout()
    plt.savefig('outputs/forecasts/componentes_previsao.png', dpi=300)
    print("  ✓ Gráfico salvo: componentes_previsao.png")
    plt.close()

def analisar_resultados(previsao, df_prophet):
    """Analisa e apresenta os resultados da previsão"""
    print("\n" + "="*60)
    print("RESULTADOS DA PREVISÃO")
    print("="*60)
    
    # Últimos dados históricos
    ultimo_ano_real = df_prophet['ds'].dt.year.max()
    ultimo_valor_real = df_prophet[df_prophet['ds'].dt.year == ultimo_ano_real]['y'].values[0]
    
    print(f"\n📊 DADOS HISTÓRICOS:")
    print(f"  Último ano com dados reais: {ultimo_ano_real}")
    print(f"  Vendas no último ano: {ultimo_valor_real:.2f}M de cópias")
    
    # Previsões futuras
    previsoes_futuras = previsao[previsao['ds'].dt.year > ultimo_ano_real]
    
    print(f"\n🔮 PREVISÕES PARA O FUTURO:")
    for _, row in previsoes_futuras.iterrows():
        ano = row['ds'].year
        valor_previsto = row['yhat']
        margem_inferior = row['yhat_lower']
        margem_superior = row['yhat_upper']
        
        print(f"  {ano}: {valor_previsto:.2f}M de cópias")
        print(f"       (Intervalo: {margem_inferior:.2f}M - {margem_superior:.2f}M)")
    
    # Tendência
    tendencia_media = previsoes_futuras['yhat'].mean()
    if tendencia_media > ultimo_valor_real:
        tendencia = "CRESCIMENTO"
        variacao = ((tendencia_media - ultimo_valor_real) / ultimo_valor_real) * 100
    else:
        tendencia = "QUEDA"
        variacao = ((ultimo_valor_real - tendencia_media) / ultimo_valor_real) * 100
    
    print(f"\n📈 TENDÊNCIA GERAL:")
    print(f"  Direção: {tendencia}")
    print(f"  Variação média: {variacao:.1f}%")
    
    print("\n" + "="*60)
    
    # Salva previsões em CSV
    previsoes_futuras[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].to_csv(
        'outputs/forecasts/previsoes_detalhadas.csv', 
        index=False
    )
    print("  ✓ Previsões detalhadas salvas em: previsoes_detalhadas.csv")

def gerar_relatorio_previsao():
    """Gera relatório em texto sobre a previsão"""
    print("\nGerando relatório...")
    
    with open('outputs/forecasts/relatorio_previsao.txt', 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("RELATÓRIO DE PREVISÃO DE VENDAS\n")
        f.write("Modelo: Facebook Prophet\n")
        f.write("="*60 + "\n\n")
        
        f.write("SOBRE O MODELO:\n")
        f.write("O Facebook Prophet é um modelo de séries temporais que\n")
        f.write("identifica padrões e tendências em dados históricos para\n")
        f.write("fazer previsões sobre o futuro.\n\n")
        
        f.write("ARQUIVOS GERADOS:\n")
        f.write("1. previsao_vendas.png - Gráfico da previsão\n")
        f.write("2. componentes_previsao.png - Análise de componentes\n")
        f.write("3. previsoes_detalhadas.csv - Valores detalhados\n")
        f.write("\n" + "="*60 + "\n")
    
    print("  ✓ Relatório salvo: relatorio_previsao.txt")

def main():
    """Função principal que executa todo o processo de previsão"""
    print("="*60)
    print("PREVISÃO DE VENDAS COM PROPHET")
    print("="*60)
    
    try:
        # Carrega dados limpos
        print("\nCarregando dados...")
        df = pd.read_csv('data/processed/kaggle_limpo.csv')
        print(f"  ✓ {len(df)} registros carregados")
        
        # Prepara dados
        df_prophet = preparar_dados_prophet(df)
        
        # Treina modelo
        modelo = treinar_modelo(df_prophet)
        
        # Faz previsões
        previsao = fazer_previsao(modelo, periodos_futuros=5)
        
        # Visualiza resultados
        visualizar_previsao(modelo, previsao, df)
        
        # Analisa resultados
        analisar_resultados(previsao, df_prophet)
        
        # Gera relatório
        gerar_relatorio_previsao()
        
        print("\n" + "="*60)
        print("✓ PREVISÃO CONCLUÍDA COM SUCESSO!")
        print("✓ Resultados salvos em: outputs/forecasts/")
        print("="*60)
        
    except FileNotFoundError:
        print("\n❌ ERRO: Dados não encontrados.")
        print("Execute os scripts de coleta e limpeza primeiro.")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        print("\nDica: Se o erro for com o Prophet, tente reinstalar:")
        print("  pip uninstall prophet")
        print("  pip install prophet")

if __name__ == "__main__":
    main()