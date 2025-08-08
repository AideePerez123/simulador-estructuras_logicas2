{
    "automata": [
        {
            "id": "automaton_1",
            "states": ["q0", "q1", "q2"],
            "alphabet": ["0", "1"],
            "transitions": [
                {"state": "q0", "symbol": "0", "next_state": "q0"},
                {"state": "q0", "symbol": "1", "next_state": "q1"},
                {"state": "q1", "symbol": "0", "next_state": "q2"},
                {"state": "q1", "symbol": "1", "next_state": "q0"},
                {"state": "q2", "symbol": "0", "next_state": "q1"},
                {"state": "q2", "symbol": "1", "next_state": "q2"}
            ],
            "initial_state": "q0",
            "accept_states": ["q1"],
            "test_strings": ["0", "10", "101", "1011", ""]
        },
        {
            "id": "automaton_2",
            "states": ["q0", "q1"],
            "alphabet": ["0", "1"],
            "transitions": [
                {"state": "q0", "symbol": "0", "next_state": "q0"},
                {"state": "q0", "symbol": "1", "next_state": "q1"},
                {"state": "q1", "symbol": "0", "next_state": "q1"},
                {"state": "q1", "symbol": "1", "next_state": "q0"}
            ],
            "initial_state": "q0",
            "accept_states": ["q1"],
            "test_strings": ["00", "001"]
        }
    ]
}