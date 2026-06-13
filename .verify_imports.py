import importlib,sys
mods=['flask','dotenv','groq']
for m in mods:
    try:
        importlib.import_module(m)
        print(m,'OK')
    except Exception as e:
        print(m,'ERR',type(e).__name__,e)
        sys.exit(1)
print('ALL_OK')
