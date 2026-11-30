from dataclasses import dataclass
from enum import Enum
from typing import Any
from TokenTypes import TokenType

@dataclass
class Token:
    type: TokenType
    value: Any
    linea: int
    columna: int = 1
    posicion: int= 0

    def __str__(self) -> str:
        return f"Token({self.type}, {repr(self.value)}, linea={self.linea},col={self.columna})"

    def __repr__(self) -> str:
        return (f"Token(type={self.type}, value={self.value}, linea={self.linea},columna={self.columna}, posicion={self.posicion})")

    def __eq__(self,other) -> bool:
        if not isinstance(other, Token):
            return False
        return self.type == other.type

    #token.is_type(TokenType.NUMERO)
    def is_type(self,token_type: TokenType) -> bool:
        return  self.type == token_type

    #token.has_value ("avanzar")
    def has_value(self, expected_value: Any) -> bool:
        return self.value == expected_value

    #token.matches(TokenType.NUMERO,100)
    def matches_value(self,token_type: TokenType, value: Any = None) -> bool:
        if value is None:
            return self.is_type(token_type)
        return self.is_type(token_type)

    #Metodos especificos para tipos comunes
    def is_sentence(self)->bool:
        return self.is_type(TokenType.SENTENCIA)

    def is_numeric(self)->bool:
        return self.is_type(TokenType.NUMERO)

    def is_identifier(self)->bool:
        return self.is_type(TokenType.ID)

    def is_string(self)->bool:
        return self.is_type(TokenType.CADENA)

    def is_boolean(self)->bool:
        return self.is_type(TokenType.BOOLEANO)

    def is_keyword(self)->bool:
        return self.type in [
            TokenType.SI,
            TokenType.ENTONCES,
            TokenType.SINO,
            TokenType.FIN_SI,
            TokenType.MIENTRAS,
            TokenType.PARA,
            TokenType.FIN_MIENTRAS,
            TokenType.FIN_PARA,
            TokenType.REPETIR,
            TokenType.FIN_REPETIR,
            TokenType.FUNCION,
        ]

    def is_operator(self) -> bool:
        return self.type in [
            TokenType.ASIGNACION,
            TokenType.SUMA,
            TokenType.RESTA,
            TokenType.MULTIPLICACION,
            TokenType.DIVISION,
            TokenType.MODULO,
            TokenType.IGUAL,
            TokenType.DIFERENTE,
            TokenType.MENOR,
            TokenType.MAYOR,
            TokenType.MENOR_IGUAL,
            TokenType.MAYOR_IGUAL,
            TokenType.AND,
            TokenType.OR,
            TokenType.NOT,
        ]

    def is_comparison_operator(self) -> bool:
        return self.type in [
            TokenType.IGUAL,
            TokenType.DIFERENTE,
            TokenType.MENOR,
            TokenType.MAYOR,
            TokenType.MENOR_IGUAL,
            TokenType.MAYOR_IGUAL,
        ]

    def is_arithmetic_operator(self) -> bool:
        return self.type in [
            TokenType.SUMA,
            TokenType.RESTA,
            TokenType.MULTIPLICACION,
            TokenType.DIVISION,
            TokenType.MODULO,
        ]

    def is_logical_operator(self) -> bool:
        return self.type in [
            TokenType.AND,
            TokenType.OR,
            TokenType.NOT,
        ]

    def is_delimiter(self)-> bool:
        return self.type in [
            TokenType.DOS_PUNTOS,
            TokenType.COMA,
            TokenType.PUNTO,
            TokenType.PUNTO_COMA,
        ]

    def is_grouping(self)->bool:
        return self.type in [
            TokenType.CORCHETE_IZQ,
            TokenType.CORCHETE_DER,
            TokenType.PAREN_IZQ,
            TokenType.PAREN_DER,
            TokenType.LLAVE_IZQ,
            TokenType.LLAVE_DER,
        ]

    def is_color(self)->bool:
        return self.is_type (TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    def is_if(self) -> bool:
        return self.matches_value(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches_value(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches_value(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches_value(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches_value(TokenType.REPETIR, "repetir")

    def is_asignacion(self) -> bool:
        return self.matches_value(TokenType.ASIGNACION, "=")

    def is_suma(self) -> bool:
        return self.matches_value(TokenType.SUMA, "+")

    def is_resta(self) -> bool:
        return self.matches_value(TokenType.RESTA, "-")

    def is_multiplicacion(self) -> bool:
        return self.matches_value(TokenType.MULTIPLICACION, "*")

    def is_division(self) -> bool:
        return self.matches_value(TokenType.DIVISION, "/")

    def is_module(self) -> bool:
        return self.matches_value(TokenType.MODULO, "%")

    def is_equal(self)-> bool:
        return self.matches_value(TokenType.IGUAL,"==")

    def is_different(self) -> bool:
        return self.matches_value(TokenType.DIFERENTE, "!=")

    def is_menor(self) -> bool:
        return self.matches_value(TokenType.MENOR, "<")

    def is_mayor(self) -> bool:
        return self.matches_value(TokenType.MAYOR, ">")

    def is_menorigual(self) -> bool:
        return self.matches_value(TokenType.MENOR_IGUAL, "<=")

    def is_mayorigual(self) -> bool:
        return self.matches_value(TokenType.MAYOR_IGUAL, ">=")

    def is_and(self) -> bool:
        return self.matches_value(TokenType.AND, "y")

    def is_or(self) -> bool:
        return self.matches_value(TokenType.OR, "o")

    def is_not(self) -> bool:
        return self.matches_value(TokenType.NOT, "!")

    def is_corchete_izq(self)->bool:
        return self.matches_value(TokenType.CORCHETE_IZQ,"[")

    def is_corchete_der(self)->bool:
        return self.matches_value(TokenType.CORCHETE_DER,"]")

    def is_paren_izq(self):
        return self.matches_value(TokenType.PAREN_IZQ,"(")

    def is_paren_der(self):
        return self.matches_value(TokenType.PAREN_DER,")")

    def is_llave_izq(self):
        return self.matches_value(TokenType.LLAVE_IZQ,"{")

    def is_llave_der(self):
        return self.matches_value(TokenType.LLAVE_DER,"}")

    def is_coma(self) -> bool:
        return self.matches_value(TokenType.COMA, ",")

    def is_punto(self) -> bool:
        return self.matches_value(TokenType.PUNTO, ".")

    def is_punto_coma(self) -> bool:
        return self.matches_value(TokenType.PUNTO_COMA, ";")

    def is_dos_puntos(self) -> bool:
        return self.matches_value(TokenType.DOS_PUNTOS, ":")

    def is_end_if(self) -> bool:
        return self.matches_value(TokenType.FIN_SI, "fin_si")

    def is_end_while(self) -> bool:
        return self.matches_value(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_end_for(self) -> bool:
        return self.matches_value(TokenType.FIN_PARA, "fin_para")

    def is_end_repeat(self) -> bool:
        return self.matches_value(TokenType.FIN_REPETIR, "fin_repetir")
