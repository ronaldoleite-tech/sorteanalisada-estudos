import pandas as pd
import numpy as np
from collections import Counter
from scipy.stats import kurtosis, skew

# 4. Números Primos: (Definir is_prime ANTES de ler_arquivo)
def is_prime(num):
  if num < 2: return False
  for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
  return True

# Leitura do arquivo e tratamento das linhas
def ler_arquivo(caminho_arquivo):
    concursos = []
    dezenas_list = []
    primos = []
    somas = []

    with open(caminho_arquivo, 'r', encoding='utf-8') as file:
        for line in file:
             line = line.strip() # Remove espaços extras e quebras de linha
             if line and not line.startswith('Concurso'): # Pula linhas em branco e o cabeçalho
                parts = line.split('\t') # Separando por tabulação
                try:
                    concurso = int(parts[0])
                    dezena1 = int(parts[1])
                    dezena2 = int(parts[2])
                    dezena3 = int(parts[3])
                    dezena4 = int(parts[4])
                    dezena5 = int(parts[5])
                    dezena6 = int(parts[6])
                    
                    concursos.append(concurso)
                    dezenas_list.append([dezena1, dezena2, dezena3, dezena4, dezena5, dezena6])
                    
                    # Calcular a quantidade de números primos em cada linha
                    prime_count = sum(1 for num in [dezena1, dezena2, dezena3, dezena4, dezena5, dezena6] if is_prime(num))
                    primos.append(prime_count)

                    soma = sum([dezena1, dezena2, dezena3, dezena4, dezena5, dezena6])
                    somas.append(soma)

                except (ValueError, IndexError) as e:
                    print(f"Erro ao processar a linha: {line}. Erro: {e}")
                    continue # ignora a linha e continua para a próxima

    df = pd.DataFrame({
        'Concurso': concursos,
        'Dezena_1': [dezena[0] for dezena in dezenas_list],
        'Dezena_2': [dezena[1] for dezena in dezenas_list],
        'Dezena_3': [dezena[2] for dezena in dezenas_list],
        'Dezena_4': [dezena[3] for dezena in dezenas_list],
        'Dezena_5': [dezena[4] for dezena in dezenas_list],
        'Dezena_6': [dezena[5] for dezena in dezenas_list],
        'Primos': primos,
        'Soma_dos_numeros': somas
    })
    return df

# Leitura do arquivo
caminho_arquivo = 'mega_sena.txt'
df = ler_arquivo(caminho_arquivo)

print(df.head())
print(df.info())

# ----- ANÁLISE EXPLORATÓRIA (EDA) -----

# 1. Frequência de cada número em todos os concursos
def count_frequency(df):
    all_dezenas = np.concatenate(df[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']].values)
    freq_counter = Counter(all_dezenas)
    freq_df = pd.DataFrame(freq_counter.items(), columns=['Numero','Frequencia']).sort_values('Frequencia', ascending=False).reset_index(drop=True)
    print('\nFrequência de cada número em todos os concursos:')
    print(freq_df)
    return freq_df

# 2. Frequência de cada número nos últimos 100 concursos
def count_frequency_last_n(df, n):
    df_n = df.tail(n)
    all_dezenas_n = np.concatenate(df_n[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']].values)
    freq_counter_n = Counter(all_dezenas_n)
    freq_df_n = pd.DataFrame(freq_counter_n.items(), columns=['Numero','Frequencia']).sort_values('Frequencia', ascending=False).reset_index(drop=True)
    print(f'\nFrequência de cada número nos últimos {n} concursos:')
    print(freq_df_n)
    return freq_df_n


# 3. Comparação da frequência de cada número em diferentes janelas de 100 concursos
def count_frequency_n_ranges(df, n):
    num_concursos = len(df)
    num_ranges = num_concursos // n

    for i in range(num_ranges):
        start = i * n
        end = (i + 1) * n
        df_range = df.iloc[start:end]
        all_dezenas_range = np.concatenate(df_range[['Dezena_1', 'Dezena_2', 'Dezena_3', 'Dezena_4', 'Dezena_5', 'Dezena_6']].values)
        freq_counter_range = Counter(all_dezenas_range)
        freq_df_range = pd.DataFrame(freq_counter_range.items(), columns=['Numero', 'Frequencia']).sort_values('Frequencia', ascending=False).reset_index(drop=True)
        print(f'\nFrequência de cada número entre os concursos {start+1} e {end}:')
        print(freq_df_range)
        print("-------------------------")


def analyze_primes(df, period=None):
    df_period = df if period is None else df.tail(period)

    print('\nDistribuição de números primos por sorteio:')
    print(df_period['Primos'].value_counts().sort_index())

    print('\nEstatísticas de números primos:')
    print(df_period['Primos'].describe())
    return df_period


# 5. Pares e Ímpares
def analyze_even_odd(df, period=None):
        df_period = df if period is None else df.tail(period)

        df_period['Pares'] = df_period[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']].apply(lambda row: sum(x % 2 == 0 for x in row), axis=1)
        df_period['Impares'] = df_period[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']].apply(lambda row: sum(x % 2 != 0 for x in row), axis=1)

        print('\nDistribuição de números pares por sorteio:')
        print(df_period['Pares'].value_counts().sort_index())
        print('\nDistribuição de números ímpares por sorteio:')
        print(df_period['Impares'].value_counts().sort_index())

        print('\nEstatísticas de números pares:')
        print(df_period['Pares'].describe())
        print('\nEstatísticas de números ímpares:')
        print(df_period['Impares'].describe())
        return df_period

# 6. Soma das Dezenas
def analyze_sum(df, period=None):
    df_period = df if period is None else df.tail(period)
    print('\nEstatísticas da soma das dezenas:')
    print(df_period['Soma_dos_numeros'].describe())
    print('\nSkewness (assimetria) da soma das dezenas:')
    print(skew(df_period['Soma_dos_numeros']))
    print('\nKurtosis (achatamento) da soma das dezenas:')
    print(kurtosis(df_period['Soma_dos_numeros']))
    return df_period

# 7. Análise por Coluna
def analyze_by_column(df):
    for column in df.columns[1:7]: # Ignora a coluna concurso e as colunas 'primos' e 'soma_dos_numeros'
        freq_column = df[column].value_counts().sort_index()
        print(f'\nFrequência de cada número na {column}:')
        print(freq_column)
        print("-------------------------")

# 8. Análise de Pares e Trios
def analyze_pairs_trios(df):
    all_pairs = []
    all_trios = []

    for _, row in df.iterrows():
      dezenas_sorteadas = sorted(row[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']])

      for i in range(len(dezenas_sorteadas)):
        for j in range(i + 1, len(dezenas_sorteadas)):
          all_pairs.append((dezenas_sorteadas[i], dezenas_sorteadas[j]))
          for k in range(j + 1, len(dezenas_sorteadas)):
            all_trios.append((dezenas_sorteadas[i], dezenas_sorteadas[j], dezenas_sorteadas[k]))

    freq_pairs = Counter(all_pairs)
    freq_trios = Counter(all_trios)

    freq_pairs_df = pd.DataFrame(freq_pairs.items(), columns=['Par','Frequencia']).sort_values('Frequencia', ascending=False).reset_index(drop=True)
    freq_trios_df = pd.DataFrame(freq_trios.items(), columns=['Trio','Frequencia']).sort_values('Frequencia', ascending=False).reset_index(drop=True)

    print("\nFrequência de Pares:")
    print(freq_pairs_df.head(10))
    print("\nFrequência de Trios:")
    print(freq_trios_df.head(10))

# ----- FUNÇÕES ADICIONAIS -----
# 1. Verificação da Frequência de Primos
def check_4_prime_streak(df):
  streak = 0
  max_streak = 0
  for num_primes in df['Primos']:
     if num_primes != 4:
        streak += 1
        max_streak = max(streak, max_streak)
     else:
      streak = 0
  print('\nMáximo de concursos consecutivos sem 4 números primos:', max_streak)
  return max_streak

# 2. Frequência por coluna da sugestão
def check_column_freq(df, suggested_game):
    coluna_freq = {}
    for i, column in enumerate(df.columns[1:7]):
        freq_by_column = df[column].value_counts()
        coluna_freq[column] = freq_by_column.get(suggested_game[i], 0)

    print(f"\nFrequencia da sugestão de jogo por coluna:")
    print(coluna_freq)
    return coluna_freq


# 3. Verificando se a combinação tem algum par/trio já sorteado
def check_for_previous_pairs_trios(df, suggested_game):
  pairs = []
  trios = []

  suggested_game.sort()

  for i in range(len(suggested_game)):
        for j in range(i + 1, len(suggested_game)):
           pairs.append((suggested_game[i], suggested_game[j]))
           for k in range(j + 1, len(suggested_game)):
            trios.append((suggested_game[i], suggested_game[j], suggested_game[k]))

  all_pairs = []
  all_trios = []
  for _, row in df.iterrows():
    dezenas_sorteadas = sorted(row[['Dezena_1','Dezena_2','Dezena_3','Dezena_4','Dezena_5','Dezena_6']])

    for i in range(len(dezenas_sorteadas)):
        for j in range(i + 1, len(dezenas_sorteadas)):
           all_pairs.append((dezenas_sorteadas[i], dezenas_sorteadas[j]))
           for k in range(j + 1, len(dezenas_sorteadas)):
            all_trios.append((dezenas_sorteadas[i], dezenas_sorteadas[j], dezenas_sorteadas[k]))

  freq_pairs = Counter(all_pairs)
  freq_trios = Counter(all_trios)

  pairs_in_game = [pair for pair in pairs if pair in freq_pairs]
  trios_in_game = [trio for trio in trios if trio in freq_trios]

  print("\nPaired numbers in previous draws:", pairs_in_game)
  print("Trios of numbers in previous draws:", trios_in_game)
  return pairs_in_game, trios_in_game



# ----- CHAMADA DAS FUNÇÕES DE ANÁLISE -----
all_freq_df = count_frequency(df)
last_100_freq_df = count_frequency_last_n(df, 100)
count_frequency_n_ranges(df, 100)
df_primes = analyze_primes(df)
analyze_primes(df, 100) # análise de números primos dos últimos 100 concursos
df_even_odd = analyze_even_odd(df)
analyze_even_odd(df, 100) # análise de pares e ímpares dos últimos 100 concursos
df_sum = analyze_sum(df)
analyze_sum(df, 100) # análise da soma das dezenas dos últimos 100 concursos
analyze_by_column(df)
analyze_pairs_trios(df)

# ----- FUNÇÕES DE ANÁLISE ADICIONAL -----
streak = check_4_prime_streak(df)
suggested_game = [10, 23, 31, 41, 46, 53] # Sugestão inicial
column_freq = check_column_freq(df, suggested_game)
pairs_in_game, trios_in_game = check_for_previous_pairs_trios(df, suggested_game)

# ----- PREVISÃO DE JOGO -----
def suggest_game(all_freq_df, last_100_freq_df, df_primes, df_even_odd, df_sum, check_column_freq_data, check_for_previous_pairs_trios_data):

    # Selecionando os números mais frequentes de todos os sorteios
    top_numbers_all = all_freq_df.head(12)['Numero'].tolist()

    # Selecionando os números mais frequentes dos últimos 100 sorteios
    top_numbers_last_100 = last_100_freq_df.head(12)['Numero'].tolist()

    # Combinando os mais frequentes e selecionando os 6 mais frequentes
    combined_numbers = list(set(top_numbers_all + top_numbers_last_100))
    combined_freq = Counter(np.concatenate(df[['Dezena_1', 'Dezena_2', 'Dezena_3', 'Dezena_4', 'Dezena_5', 'Dezena_6']].values))

    top_6_numbers = sorted([number for number, _ in sorted(combined_freq.items(), key=lambda item: item[1], reverse=True) if number in combined_numbers])[:6]
    
    
    # Analisando a quantidade de números primos e pares/ímpares nos últimos 100 concursos
    last_100_primes = df_primes.tail(100)['Primos'].value_counts().sort_index()
    last_100_pares = df_even_odd.tail(100)['Pares'].value_counts().sort_index()
    last_100_impares = df_even_odd.tail(100)['Impares'].value_counts().sort_index()

    # Verificando se o jogo tem um número razoável de primos, pares e ímpares (2-3 cada)
    n_primos = sum(is_prime(n) for n in top_6_numbers)
    n_pares = sum(n % 2 == 0 for n in top_6_numbers)
    n_impares = sum(n % 2 != 0 for n in top_6_numbers)
    
    # Ajustando o jogo se for necessário
    while len(top_6_numbers) > 6:
      top_6_numbers.pop()

    while n_primos < 2:
        print("Adicionando 1 número primo")
        primes_not_in_game = [num for num in range(1, 61) if is_prime(num) and num not in top_6_numbers]
        if primes_not_in_game:
            top_6_numbers.append(min(primes_not_in_game, key=lambda x: abs(x - 30)))
            n_primos = sum(is_prime(n) for n in top_6_numbers)
        else:
             break  # Se não houver mais primos, sai do loop
    while len(top_6_numbers) > 6:
      
      primes_in_game = [num for num in top_6_numbers if is_prime(num)]
      if primes_in_game and n_primos > 3:
          top_6_numbers.remove(max(primes_in_game, key=lambda x: abs(x - 30)))
          n_primos = sum(is_prime(n) for n in top_6_numbers)
      else:
          top_6_numbers.pop()    
             
    while n_primos > 3:
        print("Removendo 1 número primo")
        primes_in_game = [num for num in top_6_numbers if is_prime(num)]
        if primes_in_game:
            top_6_numbers.remove(max(primes_in_game, key=lambda x: abs(x - 30)))
            n_primos = sum(is_prime(n) for n in top_6_numbers)
        else:
            break

    while n_pares < 2:
        print("Adicionando 1 número par")
        pares_not_in_game = [num for num in range(1, 61) if num % 2 == 0 and num not in top_6_numbers]
        if pares_not_in_game:
           top_6_numbers.append(min(pares_not_in_game, key=lambda x: abs(x - 30)))
           n_pares = sum(n % 2 == 0 for n in top_6_numbers)
        else:
            break
    while len(top_6_numbers) > 6 :
       pares_in_game = [num for num in top_6_numbers if num % 2 == 0]
       if pares_in_game and n_pares > 4:
           top_6_numbers.remove(max(pares_in_game, key=lambda x: abs(x-30)))
           n_pares = sum(n % 2 == 0 for n in top_6_numbers)
       else:
         top_6_numbers.pop()
    while n_pares > 4:
      print("Removendo 1 número par")
      pares_in_game = [num for num in top_6_numbers if num % 2 == 0]
      if pares_in_game:
        top_6_numbers.remove(max(pares_in_game, key=lambda x: abs(x-30)))
        n_pares = sum(n % 2 == 0 for n in top_6_numbers)
      else:
        break
    
    while len(top_6_numbers) > 6:
      top_6_numbers.pop()


    top_6_numbers = sorted(top_6_numbers)

    sum_game = sum(top_6_numbers)
    
    while sum_game < 150:
        print("A soma é menor do que 150, ajustando")
        smallest_non_prime = min([num for num in top_6_numbers if not is_prime(num)], default=0)
        if smallest_non_prime > 0 :
           
          top_6_numbers.remove(smallest_non_prime)
          available_numbers = [num for num in range(1, 61) if num not in top_6_numbers]
          if available_numbers:
            top_6_numbers.append(max(available_numbers, key=lambda x: abs(x - 45)))
        else:
            top_6_numbers.pop()
            available_numbers = [num for num in range(1, 61) if num not in top_6_numbers]
            if available_numbers:
              top_6_numbers.append(max(available_numbers, key=lambda x: abs(x - 45)))
        top_6_numbers = sorted(top_6_numbers)
        sum_game = sum(top_6_numbers)
    while sum_game > 250:
      print("A soma é maior que 250, ajustando")
      largest_non_prime = max([num for num in top_6_numbers if not is_prime(num)], default=0)
      if largest_non_prime > 0 :
          top_6_numbers.remove(largest_non_prime)
          available_numbers = [num for num in range(1, 61) if num not in top_6_numbers]
          if available_numbers:
             top_6_numbers.append(min(available_numbers, key=lambda x: abs(x - 15)))
      else:
          top_6_numbers.pop()
          available_numbers = [num for num in range(1, 61) if num not in top_6_numbers]
          if available_numbers:
            top_6_numbers.append(min(available_numbers, key=lambda x: abs(x - 15)))
      top_6_numbers = sorted(top_6_numbers)
      sum_game = sum(top_6_numbers)
    
    top_6_numbers = sorted(top_6_numbers)
    print("\nSugestão de jogo:")
    print(top_6_numbers)

    sum_game = sum(top_6_numbers)
    print("\nSoma do jogo sugerido:", sum_game)

    if 150 <= sum_game <= 250:
        print("\nSoma dentro do intervalo ideal para a Mega Sena")
    else:
        print("\nSoma fora do intervalo ideal para a Mega Sena")
        
    return top_6_numbers


suggested_game = suggest_game(all_freq_df, last_100_freq_df, df_primes, df_even_odd, df_sum, column_freq, (pairs_in_game, trios_in_game))

print(f"Números para o próximo concurso: {suggested_game}")