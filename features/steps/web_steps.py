# Task 7a: Step Definition for the Button Click
@when('I press the "{button}" button')
def step_impl(context, button):
    button_id = button.lower() + '-btn'
    context.driver.find_element_by_id(button_id).click()

# Task 7b: Verifying for a specific name or text to be present
@then('I should see "{text_string}" in the results')
def step_impl(context, text_string):
    found = WebDriverWait(context.driver, context.WAIT_SECONDS).until(
        expected_conditions.text_to_be_present_in_element(
            (By.ID, 'search_results'),
            text_string
        )
    )
    self.assertTrue(found)

# Task 7c: Verifying for a specific name or text NOT to be present
@then('I should not see "{text_string}" in the results')
def step_impl(context, text_string):
    element = context.driver.find_element_by_id('search_results')
    error_msg = "I should not see '%s' in '%s'" % (text_string, element.text)
    self.assertTrue(text_string not in element.text, error_msg)

# Task 7d: Verifying a specific message is present
@then('I should see the message "{message}"')
def step_impl(context, message):
    found = WebDriverWait(context.driver, context.WAIT_SECONDS).until(
        expected_conditions.text_to_be_present_in_element(
            (By.ID, 'flash_message'),
            message
        )
    )
    self.assertTrue(found)
            
    