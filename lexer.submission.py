import ply.lex as lex

# Keywords
reserved = {
    'int': 'INT',
    'float': 'FLOAT',
    'if': 'IF',
    'else': 'ELSE',
    'while': 'WHILE',
    'return': 'RETURN',
}

# List of token names
tokens = [
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'ASSIGN', 'EQ', 'NEQ', 'GT', 'LT',
    'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE', 'SEMI', 'COMMA',
    'FLOAT_LITERAL', 'INT_LITERAL', 'ID',
] + list(reserved.values())

# Regular expressions for tokens
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_EQ = r'=='
t_NEQ = r'!='
t_ASSIGN = r'='
t_GT = r'>'
t_LT = r'<'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_SEMI = r';'
t_COMMA = r','


# Recognize numbers
def t_INT_LITERAL(t):
    r'\d+'
    t.value = int(t.value)
    return t

#Recognize float numbers (so cool)
def t_FLOAT_LITERAL(t):
    r'(\d+\.\d*|\.\d+)'
    return t 

#Recognize key words (even cooler)
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'ID')
    return t 

#MAKE A COMMENT
def t_comment(t):
    r'//[^\n]*'
    pass 

# Track line numbers
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Ignore spaces and tabs
t_ignore = ' \t'

# Handle illegal characters
def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)



# Build lexer
lexer = lex.lex()


# Test the lexer
data = '''
int main(){
    int x;
    x = 42;
    return x;
}
'''

lexer.input(data)

while True:
    tok = lexer.token()

    if not tok:
        break

    print(tok)
    
data = '''
// Custom code
float total;
total = 10 * 2;
if (total > 10) {
    return total;
}
'''

lexer.input(data)

while True:
    tok = lexer.token()
    if not tok:
        break
    print(tok)