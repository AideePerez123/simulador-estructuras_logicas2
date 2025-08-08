import json
import os 

class FiniteAutomaton:
    def __init__(self, automaton_id, states, alphabet, transitions, initial_state, accept_states):
        self.id = automaton_id
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.accept_states = accept_states

    def validate_string(self, input_string):
        current_state = self.initial_state
        for symbol in input_string:
            if symbol not in self.alphabet:
                return False
            current_state = self.transitions.get((current_state, symbol))
            if current_state is None:
                return False
        return current_state in self.accept_states
    def generate_diagram(self, output_dir="output"):
        dot = Digraph(comment=f"Finite Automaton {self.id}")
        dot.attr(rankdir='LR')
        
        for state in self.states:
            if state in self.accept_states:
                dot.node(state, shape='doublecircle')
            else:
                dot.node(state, shape='circle')
        
        dot.node('', shape='none')
        dot.edge('', self.initial_state, label='start')
        
        for (state, symbol), next_state in self.transitions.items():
            dot.edge(state, next_state, label=symbol)
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        dot.render(f"{output_dir}/{self.id}", format='png', cleanup=True)
        return f"{output_dir}/{self.id}.png"