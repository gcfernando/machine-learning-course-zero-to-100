"""Check one output row per submitted order before adding store names."""
from collections import Counter
import sqlite3

def join(orders,stores,validate=True):
    ids=[order for order,_ in orders]
    if len(set(ids))!=len(ids):
        raise ValueError("order IDs must be unique")
    counts=Counter(key for key,_ in stores)
    if None in counts or "" in counts:
        raise ValueError("missing lookup key")
    if validate and any(n>1 for n in counts.values()):
        raise ValueError("multiple lookup rows for one store; resolve from source")
    db=sqlite3.connect(":memory:")
    try:
        db.execute("create table orders (id text primary key, store text)")
        db.execute("create table stores (store text, name text)")
        db.executemany("insert into orders values (?,?)",orders)
        db.executemany("insert into stores values (?,?)",stores)
        rows=db.execute("select orders.id, orders.store, stores.name from orders left join stores on orders.store = stores.store order by orders.rowid, stores.rowid").fetchall()
    finally:
        db.close()
    if validate:
        assert len(rows)==len(orders)
    return rows

if __name__=="__main__":
    orders=[("A","S1"),("B","S1"),("C","S9")]
    valid=[("S1","North")]
    result=join(orders,valid)
    print("Validated rows",result)
    assert result==[("A","S1","North"),("B","S1","North"),("C","S9",None)]
    conflict=valid+[("S1","Harbor")]
    print("Diagnostic only, unchecked row count",len(join(orders,conflict,validate=False)))
    assert len(join(orders,conflict,validate=False))==5
    try:
        join(orders,conflict)
    except ValueError as error:
        print("Rejected",error)
    else:
        raise AssertionError("ambiguous lookup accepted")
    unresolved=join([("D",None),("E","S8")],valid)
    assert unresolved==[("D",None,None),("E","S8",None)]
    print("Missing order key",unresolved[0][0],"Unknown order key",unresolved[1][1])
