import base64
import struct

def visualizar_base64_bits(texto_original):
    print("--- Visualização do Base64 ---")
    
    # 1. Converter para bytes (UTF-8 para compatibilidade)
    bytes_do_texto = texto_original.encode('utf-8')
    byte_vals = list(bytes_do_texto)
    
    print(f"Texto: '{texto_original}'")
    print("\n[ Passo 1: Grupos de 8 Bits (Bytes Originais) ]")
    
    bits_8 = ""
    for i, val in enumerate(byte_vals):
        # Converte o valor decimal para binário e preenche com zeros (8 dígitos)
        bin_val = bin(val)[2:].zfill(8)
        
        # Códigos de cor para terminal (Azul para 8 bits)
        cor_8_bits = f"\033[94m{bin_val}\033[0m"
        
        print(f"Byte {i+1}: {byte_vals[i]} ({chr(byte_vals[i])}) -> {cor_8_bits}")
        bits_8 += bin_val
        
    print(f"\nConcatenação dos 8 bits: {bits_8}")
    
    # 2. Agrupar em 6 bits
    print("\n[ Passo 2: Reagrupamento em Grupos de 6 Bits ]")
    
    grupos_6_bits = [bits_8[i:i+6] for i in range(0, len(bits_8), 6)]
    indices_base64 = []
    
    for i, grupo in enumerate(grupos_6_bits):
        # Completa o último grupo com zeros à direita se necessário (Base64 Pad)
        grupo_preenchido = grupo.ljust(6, '0')
        
        # Códigos de cor para terminal (Verde para 6 bits)
        cor_6_bits = f"\033[92m{grupo_preenchido}\033[0m"
        
        # Converte o binário (6 bits) para decimal (Índice Base64)
        decimal_val = int(grupo_preenchido, 2)
        indices_base64.append(decimal_val)
        
        print(f"Grupo {i+1}: {cor_6_bits} -> Decimal: {decimal_val}")
        
    
    # 3. Mapeamento para Caracteres Base64
    BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    
    print("\n[ Passo 3: Mapeamento para Caracteres Base64 ]")
    
    # Aqui usamos o resultado real do Base64 nativo para garantir o padding correto.
    resultado_real = base64.b64encode(bytes_do_texto).decode('ascii')
    
    resultado_manual_parcial = ""
    for i, index in enumerate(indices_base64):
        # Verifica se o índice está dentro do resultado real (excluindo '=' padding)
        if i < len(resultado_real.rstrip('=')): 
            char = BASE64_CHARS[index]
            resultado_manual_parcial += char
            print(f"Índice {index} -> Caractere: {char}")
        
    print(f"\n--- Resultado Final ---")
    print(f"Base64 Manualmente Mapeado: {resultado_manual_parcial}{resultado_real[len(resultado_manual_parcial):]}")
    print(f"Base64 Real (nativo): {resultado_real}")
    
    return resultado_real

# --- Função Decode ---

def decodificar_base64(string_base64):
    # 1. Converter a string Base64 para bytes
    bytes_base64 = string_base64.encode('ascii')
    
    # 2. Decodificar os bytes Base64
    bytes_do_texto = base64.b64decode(bytes_base64)
    
    # 3. Converter os bytes originais de volta para uma string
    texto_original = bytes_do_texto.decode('ascii')
    
    return texto_original

# --- Execução  ---

texto_original = "ola mundo" 

# 1. Visualiza o processo de codificação E salva o resultado na variável
print("--- Chamada de Visualização/Codificação ---")
codificado_visualizado = visualizar_base64_bits(texto_original)

print("\n\n--- Chamada de Decodificação ---")

# 2. Decodifica usando o resultado real (codificado_visualizado)
decodificado = decodificar_base64(codificado_visualizado)

print(f"Base64 a Decodificar: {codificado_visualizado}")
print(f"Texto Decodificado: {decodificado}")
