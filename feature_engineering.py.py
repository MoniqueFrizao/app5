
import pandas as pd
import json

def extract_features(jobs_path, prospects_path, applicants_path):
    with open(jobs_path, 'r', encoding='utf-8') as f:
        jobs = json.load(f)
    with open(prospects_path, 'r', encoding='utf-8') as f:
        prospects = json.load(f)
    with open(applicants_path, 'r', encoding='utf-8') as f:
        applicants = json.load(f)

    data = []
    for job_id, job_info in jobs.items():
        if job_id not in prospects:
            continue
        for prospect in prospects[job_id]:
            applicant_id = str(prospect['codigo'])
            if applicant_id not in applicants:
                continue
            applicant = applicants[applicant_id]
            features = {}

            # Informações da vaga
            features['vaga_sap'] = int('sap' in job_info.get('perfil', {}).get('descricao', '').lower())
            features['nivel_profissional'] = job_info.get('perfil', {}).get('nivel_profissional', 'Desconhecido')
            features['nivel_ingles'] = job_info.get('perfil', {}).get('nivel_ingles', 'Desconhecido')
            features['nivel_espanhol'] = job_info.get('perfil', {}).get('nivel_espanhol', 'Desconhecido')

            # Informações do candidato
            features['nivel_academico'] = applicant.get('formacao', {}).get('nivel', 'Desconhecido')
            features['nivel_ingles_candidato'] = applicant.get('idiomas', {}).get('ingles', 'Desconhecido')
            features['nivel_espanhol_candidato'] = applicant.get('idiomas', {}).get('espanhol', 'Desconhecido')
            features['area_atuacao'] = applicant.get('profissional', {}).get('area_atuacao', 'Desconhecido')

            # Tempo de resposta (simulado pelo tamanho do comentário)
            features['tempo_resposta'] = len(prospect.get('comentario', ''))

            # Palavras-chave técnicas no CV
            cv_text = applicant.get('cv', '').lower()
            keywords = ['python', 'java', 'sql', 'sap', 'cloud', 'aws', 'azure']
            for kw in keywords:
                features[f'kw_{kw}'] = int(kw in cv_text)

            # Expressões de motivação no comentário
            motivation_keywords = ['interesse', 'desafio', 'motivado', 'comprometido']
            features['motivacao'] = sum(1 for word in motivation_keywords if word in prospect.get('comentario', '').lower())

            # Target: contratado ou não
            features['contratado'] = int(prospect.get('situacao', '').lower() == 'contratado')

            data.append(features)

    return pd.DataFrame(data)
