function_name = input("Enter built-in function name: ")

functions = {
    "len": len,
    "sum": sum,
    "max": max,
    "min": min,
    "sorted": sorted,
    "abs": abs
}

if function_name in functions:
    help(functions[function_name])
else:
    print("Function not available in this program.")
