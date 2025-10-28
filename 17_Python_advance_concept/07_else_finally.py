try:
    x = 1 / 1
except Exception as e:
    print(e)


# executed if no exception occurs
else:
    print("No exceptions occurred. The result is:", x)

# something always executed
finally:
    print("Execution of the try-except block is complete.")

#  We can use this simple pritn statement to show that the program continues to run, but we are use finnaly as normal print will not execute if we use function.
print("Continuing with the rest of the program...")