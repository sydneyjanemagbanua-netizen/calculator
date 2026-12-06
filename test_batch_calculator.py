from batch_calculator import process_calculation

def test_process_calculation():

    assert process_calculation("add", "6.5", "7") == ("OK", 13.5, "")
    assert process_calculation("subtract", "10", "9") == ("OK", 1.0, "")
    assert process_calculation("multiply", "2", "4") == ("OK", 8.0, "")
    assert process_calculation("divide", "500", "5") == ("OK", 100.0, "")
    
    assert process_calculation("power", "3", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
    
    assert process_calculation("add", "xyz", "9") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("subtract", "3.14159", "2") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("multiply", "1001", "6") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("divide", "inf", "1") == ("ERROR", "", "INVALID_NUMBER")
    
    assert process_calculation("divide", "50", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
	
