"""Extrai linhas de texto de imagens usando o Amazon Textract."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def validate_image(image_path: Path) -> None:
    """Valida a existência e a extensão do arquivo de entrada."""
    if not image_path.is_file():
        raise FileNotFoundError(f"Imagem não encontrada: {image_path}")

    if image_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        formats = ", ".join(sorted(SUPPORTED_EXTENSIONS))
        raise ValueError(f"Formato não suportado. Utilize: {formats}")


def extract_text_from_image(image_path: Path, region: str) -> str:
    """Envia uma imagem ao Textract e retorna os blocos do tipo LINE."""
    validate_image(image_path)

    textract = boto3.client("textract", region_name=region)
    image_bytes = image_path.read_bytes()
    response = textract.detect_document_text(Document={"Bytes": image_bytes})

    lines = [
        block["Text"]
        for block in response.get("Blocks", [])
        if block.get("BlockType") == "LINE" and block.get("Text")
    ]
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    """Lê os argumentos informados pela linha de comando."""
    parser = argparse.ArgumentParser(
        description="Transcreve uma imagem usando o Amazon Textract."
    )
    parser.add_argument(
        "--image",
        required=True,
        type=Path,
        help="Caminho para uma imagem JPEG ou PNG.",
    )
    parser.add_argument(
        "--region",
        default="us-east-1",
        help="Região AWS utilizada pelo cliente (padrão: us-east-1).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Arquivo TXT opcional para salvar a transcrição.",
    )
    return parser.parse_args()


def main() -> int:
    """Executa a transcrição e trata erros comuns de entrada e da AWS."""
    args = parse_args()

    try:
        extracted_text = extract_text_from_image(args.image, args.region)

        if not extracted_text:
            print("Nenhum texto foi identificado na imagem.")
            return 0

        print("Texto extraído da imagem:")
        print("-" * 40)
        print(extracted_text)

        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(extracted_text + "\n", encoding="utf-8")
            print(f"\nResultado salvo em: {args.output}")

        return 0
    except FileNotFoundError as error:
        print(f"Erro: {error}", file=sys.stderr)
    except ValueError as error:
        print(f"Erro: {error}", file=sys.stderr)
    except NoCredentialsError:
        print(
            "Erro: credenciais AWS não encontradas. Execute 'aws configure'.",
            file=sys.stderr,
        )
    except ClientError as error:
        message = error.response.get("Error", {}).get("Message", str(error))
        print(f"Erro retornado pela AWS: {message}", file=sys.stderr)
    except BotoCoreError as error:
        print(f"Erro de comunicação com a AWS: {error}", file=sys.stderr)

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
