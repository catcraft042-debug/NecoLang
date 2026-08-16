class NecoError(Exception):
    pass


def syntax_error(line, code):
    print(f"\n文法エラー ({line}行目)")
    print(f"    {code}")
    raise NecoError()


def name_error(line, name):
    print(f"\nネームエラー ({line}行目)")
    print(f'    "{name}" は定義されていません。')
    raise NecoError()