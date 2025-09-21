import pandas as pd
import os

def consolidate_excel_files(source_folder_path: str, destination_folder_path: str, output_filename: str) -> str:
    try:
        if not output_filename.endswith('.xlsx'):
            output_filename += '.xlsx'

        all_dataframes = []
        files_in_folder = os.listdir(source_folder_path)
        excel_files = [file for file in files_in_folder if file.endswith('.xlsx')]

        if not excel_files:
            return "Nenhum arquivo Excel (.xlsx) encontrado na pasta de origem."

        for file_name in excel_files:
            file_path = os.path.join(source_folder_path, file_name)
            df = pd.read_excel(file_path)
            all_dataframes.append(df)

        if not all_dataframes:
            return "Os arquivos Excel encontrados estão vazios ou não puderam ser lidos."

        consolidated_df = pd.concat(all_dataframes, ignore_index=True)

        # Usar o nome do arquivo fornecido pelo usuário
        output_path = os.path.join(destination_folder_path, output_filename)

        consolidated_df.to_excel(output_path, index=False)

        return f"Sucesso! {len(excel_files)} arquivos foram consolidados em '{output_filename}'."

    except Exception as e:
        return f"Ocorreu um erro: {e}"