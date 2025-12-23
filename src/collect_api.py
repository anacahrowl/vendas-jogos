"""
Script de Coleta de Dados da API RAWG
Busca informações sobre jogos de PS4 e PS5
"""

import requests
import pandas as pd
import time
from datetime import datetime

# Sua chave da API RAWG (substitua pela sua chave real)
API_KEY = "06ca69f48dc9448493321b8f3a84e90c"
BASE_URL = "https://api.rawg.io/api/games"

def buscar_jogos(plataforma, paginas=5):
    """
    Busca jogos de uma plataforma específica
    
    Parâmetros:
    - plataforma: ID da plataforma (187 para PS5, 18 para PS4)
    - paginas: quantas páginas de resultados buscar (cada página tem ~20 jogos)
    """
    print(f"Buscando jogos da plataforma {plataforma}...")
    
    jogos = []
    
    for pagina in range(1, paginas + 1):
        print(f"  Página {pagina}/{paginas}...")
        
        # Parâmetros da requisição
        params = {
            'key': API_KEY,
            'platforms': plataforma,
            'page': pagina,
            'page_size': 20  # Quantos jogos por página
        }
        
        # Faz a requisição à API
        response = requests.get(BASE_URL, params=params)
        
        # Verifica se deu erro
        if response.status_code != 200:
            print(f"  Erro na requisição: {response.status_code}")
            continue
        
        # Converte a resposta para JSON
        data = response.json()
        
        # Extrai informações de cada jogo
        for jogo in data['results']:
            jogos.append({
                'nome': jogo['name'],
                'data_lancamento': jogo['released'],
                'rating': jogo['rating'],
                'metacritic': jogo.get('metacritic', None),
                'generos': ', '.join([g['name'] for g in jogo.get('genres', [])]),
                'plataforma': 'PS5' if plataforma == 187 else 'PS4',
                'playtime_media': jogo.get('playtime', 0),
                'avaliacao_contagem': jogo.get('ratings_count', 0)
            })
        
        # Aguarda 1 segundo para não sobrecarregar a API
        time.sleep(1)
    
    return jogos

def main():
    """Função principal que executa todo o processo"""
    print("="*60)
    print("COLETA DE DADOS DE JOGOS - API RAWG")
    print("="*60)
    print()
    
    # Verifica se a API Key foi configurada
    if API_KEY == "SUA_CHAVE_AQUI":
        print("ERRO: Você precisa colocar sua API Key no código!")
        print("Acesse rawg.io/apidocs para obter sua chave gratuita.")
        return
    
    # Busca jogos de PS5
    jogos_ps5 = buscar_jogos(plataforma=187, paginas=5)
    print(f"✓ {len(jogos_ps5)} jogos de PS5 coletados")
    print()
    
    # Busca jogos de PS4
    jogos_ps4 = buscar_jogos(plataforma=18, paginas=5)
    print(f"✓ {len(jogos_ps4)} jogos de PS4 coletados")
    print()
    
    # Combina todos os jogos
    todos_jogos = jogos_ps5 + jogos_ps4
    
    # Converte para DataFrame do pandas
    df = pd.DataFrame(todos_jogos)
    
    # Salva em CSV
    caminho_saida = 'data/raw/jogos_api.csv'
    df.to_csv(caminho_saida, index=False, encoding='utf-8-sig')
    
    print("="*60)
    print(f"✓ Dados salvos em: {caminho_saida}")
    print(f"✓ Total de jogos coletados: {len(todos_jogos)}")
    print("="*60)
    
    # Mostra uma prévia dos dados
    print("\nPrévia dos dados:")
    print(df.head())

if __name__ == "__main__":
    main()