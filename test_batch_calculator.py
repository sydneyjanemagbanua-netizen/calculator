from batch_calculator import process_calculation

def test_process_calculation():
	assert process_calculation("multiply", "2", "4") == ("OK", 8, "")
