import sys
from google import genai
from google.genai import types

print("Python version:", sys.version)
print("google-genai version:")
try:
    import google.genai
    # Print the package version
    import pkg_resources
    print("pkg_resources version:", pkg_resources.get_distribution("google-genai").version)
except Exception as e:
    print("Error getting version:", e)

# Let's check the attributes of types.LiveServerMessage or similar if they exist
print("\nChecking google.genai.types for Live response classes:")
for name in dir(types):
    if "Live" in name or "Server" in name or "Message" in name:
        print(" -", name)

# Let's inspect types.LiveServerMessage if it exists
if hasattr(types, 'LiveServerMessage'):
    print("\nAttributes of types.LiveServerMessage:")
    # Using pydantic's model_fields or dir
    cls = getattr(types, 'LiveServerMessage')
    if hasattr(cls, 'model_fields'):
        print("Fields:")
        for f in cls.model_fields:
            print(f"  {f}: {cls.model_fields[f]}")
    else:
        print(dir(cls))
else:
    print("\nLiveServerMessage not found in types.")
