
import os


from services.offmark_service import OffmarkService
from services.cryptography_service import CryptographyService

import cProfile
import pstats

video_path = "media/raw/in.mp4"

criptography_service = CryptographyService()
user_id = 1
payload_watermark = criptography_service.encrypt_id(user_id)
output_path = "media/out.mp4"

in_file = os.path.abspath(video_path)
out_file = os.path.abspath(output_path)

offmark_service = OffmarkService()
profiler = cProfile.Profile()
profiler.enable()

offmark_service.mark(video_path, payload_watermark, output_path)

profiler.disable()
stats = pstats.Stats(profiler).sort_stats('cumulative')

log_filename = 'logs_test/profiling_log.txt'

# Abrindo o arquivo de log para gravar os resultados
with open(log_filename, 'w') as f:
    # Processando o perfil gerado e redirecionando a saída para o arquivo
    stats = pstats.Stats(profiler, stream=f).sort_stats('cumulative')
    stats.print_stats() 