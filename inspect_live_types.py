from google.genai import types

def inspect_class(cls_name):
    if hasattr(types, cls_name):
        print(f"\nFields of {cls_name}:")
        cls = getattr(types, cls_name)
        if hasattr(cls, 'model_fields'):
            for f in cls.model_fields:
                print(f"  {f}: {cls.model_fields[f]}")
        else:
            print(dir(cls))
    else:
        print(f"\n{cls_name} not found.")

inspect_class("LiveServerContent")
inspect_class("LiveModelTurn")
inspect_class("Part")
inspect_class("Blob")
