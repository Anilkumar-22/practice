from behave import given,when,then

@given("I add 1 plus 1")
def add_1_plus_1(context):
    context.one = "created_in I add 1 plus 1"
    print(1+1)


