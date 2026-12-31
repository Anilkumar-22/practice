from behave import when

@when("I add 2 plus 2")
def add_2_plus_2(context):
    print(2+2, context.one)