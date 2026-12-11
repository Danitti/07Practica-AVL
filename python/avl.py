# avl.py
# Practica 07 - Arboles AVL.
#
# Un AVL es un arbol binario de busqueda (BST) en el que, en TODOS los nodos,
# las alturas de los dos subarboles se diferencian como mucho en 1:
#
#     factor_equilibrio(nodo) = altura(nodo.izq) - altura(nodo.der)  en {-1, 0, 1}
#
# Cada nodo guarda su altura para no tener que recalcularla (convenio de
# teoria: arbol vacio = -1, hoja = 0).
#
# Hay que completar las funciones marcadas con TODO (cada una lanza ahora
# NotImplementedError) y sustituir cada "O(?)" por el coste que consigue tu
# implementacion. Lo que ya esta escrito no se toca: los tests dependen de los
# nombres (clave, izq, der, altura).
#
# Orden de trabajo y tests de cada paso:
#   1. rotar_derecha, rotar_izquierda  -> test_avl.PruebasRotaciones
#   2. equilibrar                      -> test_avl.PruebasEquilibrar
#   3. insertar                        -> test_avl.PruebasInsertar
# Ampliacion (opcional): es_avl        -> test_avl.PruebasAmpliacion
#   (se salta mientras no la hagas).
#
# Ejecutar los tests:
#   python3 -m unittest -v test_avl
#
# Para ver tu arbol (utilidades.py ya esta hecho):
#   from utilidades import dibujar
#   print(dibujar(construir([1, 2, 3, 4, 5, 6, 7])))


class Nodo:
    # __slots__: cada nodo solo tiene hueco para estos cuatro campos.
    __slots__ = ("clave", "izq", "der", "altura")

    def __init__(self, clave, izq=None, der=None):
        self.clave = clave
        self.izq = izq
        self.der = der
        self.altura = 1 + max(altura(izq), altura(der))


# ------------------------------------------------------------ ya hechas

def altura(nodo):
    """Altura guardada en el nodo. Arbol vacio: -1. Coste O(1)."""
    return -1 if nodo is None else nodo.altura


def actualizar_altura(nodo):
    """Recalcula la altura de nodo a partir de la de sus hijos. Coste O(1).
    Solo es correcta si las alturas de los hijos ya estan bien."""
    nodo.altura = 1 + max(altura(nodo.izq), altura(nodo.der))


def factor_equilibrio(nodo):
    """altura(izq) - altura(der). Positivo: pesa mas la izquierda. O(1)."""
    return altura(nodo.izq) - altura(nodo.der)


def inorden(raiz):
    """Lista de claves en inorden: en un BST salen ordenadas."""
    salida = []

    def visitar(nodo):
        if nodo is not None:
            visitar(nodo.izq)
            salida.append(nodo.clave)
            visitar(nodo.der)

    visitar(raiz)
    return salida


def construir(claves):
    """Inserta las claves, en ese orden, en un AVL vacio y devuelve la raiz."""
    raiz = None
    for clave in claves:
        raiz = insertar(raiz, clave)
    return raiz


# ------------------------------------------------------------ ejercicio 1

# Define la rotación simple a la derecha del subárbol cuya raíz es y.
def rotar_derecha(y: Nodo):
    """Rotacion simple a la derecha sobre y (y.izq no es None).

            y                x
           / \\              / \\
          x   T3    ->     T1   y
         / \\                   / \\
        T1  T2                T2  T3

    Devuelve x, la nueva raiz del subarbol, con las alturas actualizadas.
    Coste: tiempo O(1), memoria extra O(1)."""
    # Tiempo: O(1); memoria adicional: O(1).
    # Cambia un número constante de enlaces/alturas; no recorre ni copia el subárbol.
    
    # Guarda el hijo izquierdo de y, que se convertirá en la nueva raíz.
    x = y.izq
    
    # Coloca el subárbol derecho de x como nuevo hijo izquierdo de y.
    y.izq = x.der
    # Coloca y como hijo derecho de x, completando el cambio de enlaces.
    x.der = y
    # Recalcula primero la altura de y, que ha quedado más abajo.
    actualizar_altura(y)
    # Recalcula después la altura de x usando la altura ya corregida de su hijo.
    actualizar_altura(x)
    
    # Devuelve x para que quien llama enlace la nueva raíz del subárbol.
    return x    


# Define la rotación simple a la izquierda del subárbol cuya raíz es x.
def rotar_izquierda(x: Nodo):
    """Rotacion simple a la izquierda sobre x (x.der no es None). Simetrica.
    Coste: tiempo O(1), memoria extra O(1)."""
    # Tiempo: O(1); memoria adicional: O(1).
    # Cambia un número constante de enlaces/alturas; no recorre ni copia el subárbol.
    
    # Guarda el hijo derecho de x, que pasará a ser la raíz del subárbol.
    y = x.der
    
    # Coloca el subárbol izquierdo de y como nuevo hijo derecho de x.
    x.der = y.izq
    # Coloca x como hijo izquierdo de y, completando la rotación.
    y.izq = x
    
    # Actualiza primero la altura de x, que ahora está por debajo de y.
    actualizar_altura(x)
    # Actualiza después la altura de y con las alturas de sus hijos ya corregidas.
    actualizar_altura(y)
    
    # Devuelve y como nueva raíz que debe enlazar la llamada superior.
    return y


# ------------------------------------------------------------ ejercicio 2

# Define la actualización de altura y el reequilibrado de un nodo con hijos ya AVL.
def equilibrar(nodo: Nodo):
    """Actualiza la altura de nodo y, si su factor de equilibrio es 2 o -2,
    aplica la rotacion que corresponde (los cuatro casos). Los dos subarboles
    de nodo ya son AVL. Devuelve la raiz del subarbol ya equilibrado.
    Coste: tiempo O(1), memoria extra O(1)."""
    # Tiempo: O(1); memoria adicional: O(1).
    # Cambia un número constante de enlaces/alturas; no recorre ni copia el subárbol.
    
    # Recalcula la altura del nodo a partir de las alturas guardadas de sus hijos.
    actualizar_altura(nodo)
    # Calcula altura izquierda menos altura derecha para detectar el desequilibrio.
    factor_equilibrio_nodo = factor_equilibrio(nodo)
    
    # Comprueba si la diferencia de alturas ya está entre -1 y 1.
    if factor_equilibrio_nodo >= -1 and factor_equilibrio_nodo <= 1:
        # Devuelve el mismo nodo porque no necesita ninguna rotación.
        return nodo
    
    # Comprueba si el subárbol izquierdo tiene dos niveles más que el derecho.
    if factor_equilibrio_nodo == 2:
        # Actualiza la altura guardada del hijo izquierdo antes de consultar su equilibrio.
        actualizar_altura(nodo.izq)
        # Obtiene el factor de equilibrio de ese hijo para decidir la rotación.
        factor_equilibrio_izq = factor_equilibrio(nodo.izq)
        
        # Comprueba si el hijo izquierdo pesa hacia la izquierda o está equilibrado.
        if factor_equilibrio_izq >= 0:
            # Corrige ese caso con una rotación simple a la derecha y devuelve la nueva raíz.
            return rotar_derecha(nodo)
        
        # Entra cuando el hijo izquierdo pesa hacia la derecha: caso izquierda-derecha.
        else: # factor_equilibrio_izq < 0
            # Rota primero ese hijo a la izquierda y vuelve a enlazar la raíz resultante.
            nodo.izq = rotar_izquierda(nodo.izq)
            # Rota después el nodo a la derecha para completar la rotación doble.
            return rotar_derecha(nodo)
    
    # Comprueba el caso simétrico: el subárbol derecho tiene dos niveles más.
    if factor_equilibrio_nodo == -2:
        # Actualiza la altura guardada del hijo derecho.
        actualizar_altura(nodo.der)
        # Obtiene el factor de equilibrio del hijo derecho para elegir la corrección.
        factor_equilibrio_nodo_der = factor_equilibrio(nodo.der)
        
        # Comprueba si ese hijo pesa hacia la derecha o está equilibrado.
        if factor_equilibrio_nodo_der <= 0:
            # Corrige ese caso con una rotación simple a la izquierda.
            return rotar_izquierda(nodo)
        
        # Entra cuando el hijo derecho pesa hacia la izquierda: caso derecha-izquierda.
        else:
            # Rota primero el hijo derecho a la derecha y guarda su nueva raíz.
            nodo.der = rotar_derecha(nodo.der)
            # Rota después el nodo a la izquierda y devuelve la raíz del subárbol corregido.
            return rotar_izquierda(nodo)
    


# ------------------------------------------------------------ ejercicio 3

# Define la inserción de una clave en un AVL y devuelve la raíz que resulte.
def insertar(raiz: Nodo, clave):
    """Inserta clave en el AVL de raiz `raiz` y devuelve la nueva raiz.
    Si la clave ya esta, el arbol no cambia.
    Coste: tiempo O(log(n)), memoria extra O(log(n))."""
    # Tiempo y memoria adicional: O(log(n+1)+1), por la recursión y, como mucho, un nodo nuevo.
    # n = número de nodos del árbol antes de insertar; se supone que ya es AVL.
    

    # Comprueba si se ha llegado a una posición vacía donde insertar.
    if raiz is None:
        # Crea y devuelve una hoja nueva con la clave recibida.
        return Nodo(clave)
    
    # Comprueba si la clave debe ir en el subárbol izquierdo según el orden del BST.
    if clave < raiz.clave:
        # Inserta recursivamente a la izquierda y enlaza su posible nueva raíz.
        raiz.izq = insertar(raiz.izq, clave)
    
    # Comprueba si la clave debe ir en el subárbol derecho.
    elif clave > raiz.clave:
        # Inserta recursivamente a la derecha y enlaza la raíz resultante.
        raiz.der = insertar(raiz.der, clave)
    
    # Entra cuando la clave coincide con la de la raíz actual.
    else:
        # Devuelve el nodo sin insertar un duplicado.
        return raiz
    
    # Actualiza y equilibra al volver de la recursión, devolviendo la raíz que corresponda.
    return equilibrar(raiz)


# ------------------------------------------------------------ ampliacion
        
        

def es_avl(raiz: Nodo):
    """True si el arbol es un BST (claves estrictamente crecientes en inorden)
    y TODOS sus nodos tienen factor de equilibrio -1, 0 o 1. No se fia del
    campo altura: lo calcula. Un solo recorrido.
    Coste: tiempo O(n), memoria extra O(n)."""
    # Ampliación. Tiempo O(n); memoria adicional O(h+1), peor O(n).
    # n = número de nodos del árbol/subárbol examinado; h = su altura. La entrada puede no ser AVL.
    

    return _es_avl(raiz, None, None)[0]
    
    
def _es_avl(nodo: Nodo, limite_inferior, limite_superior):
    # Ampliación. Tiempo O(n); memoria adicional O(h+1), peor O(n).
    # n = número de nodos del árbol/subárbol examinado; h = su altura. La entrada puede no ser AVL.
    if nodo is None:
        return True, -1
        
        

    if limite_inferior is not None:
        if nodo.clave <= limite_inferior:
            return False, -1
    if limite_superior is not None:
        if nodo.clave >= limite_superior:
            return False, -1
    
    if (nodo.izq is not None and nodo.izq.clave >= nodo.clave):
        return False, -1
    
    if (nodo.der is not None and nodo.der.clave <= nodo.clave):
        return False, -1
    
    
    factor_raiz = factor_equilibrio(nodo)
    if factor_raiz >= 2 or factor_raiz <= -2:
        return False, -1
    
    izq_valido, altura_izq =  _es_avl(nodo.izq, limite_inferior, nodo.clave)
    der_valido, altura_der = _es_avl(nodo.der, nodo.clave, limite_superior)
    
    valido = izq_valido and der_valido and abs(altura_izq - altura_der) <= 1
    
    altura_actual = 1 + max(altura_izq, altura_der)
    
    return valido, altura_actual