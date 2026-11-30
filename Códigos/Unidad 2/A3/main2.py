import sys
from error_handler import ErrorHandler
from Token import Token
from error_report import ErrorReporter
from Scanner2 import Scanner

def main():
    code = """
avanzar 100 $
girar 90
si verdadero entonces
rotulo Hola Mundo"
fin_si
"""
    error_handler = ErrorHandler()

    scanner = Scanner(code,error_handler)

    tokens = scanner.scan_tokens()

    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    if error_handler.errores:
        print("\nSe encontraron errores léxicos. No se puede continuar con el análisis.")
        sys.exit(1)

    # Mostrar tokens
    print("\nAnálisis léxico completado sin errores.")
    for token in tokens:
        print(token)

if __name__ == "__main__":
    main()