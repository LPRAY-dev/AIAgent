from functions.get_files_info import get_files_info

result1 = get_files_info("calculator", ".")
print(f"Result for current directory:\n  {result1.replace('\n', '\n  ')}")

result2 = get_files_info("calculator", "pkg")
print(f"Result for 'pkg' directory:\n  {result2.replace('\n', '\n  ')}")

result3 = get_files_info("calculator", "/bin")
print(f"Result for 'pkg' directory:\n  {result3.replace('\n', '\n  ')}")

result4 = get_files_info("calculator", "../")
print(f"Result for 'pkg' directory:\n  {result4.replace('\n', '\n  ')}")