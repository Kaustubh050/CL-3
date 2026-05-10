import numpy as np
import pygad
import tensorflow as tf
from sklearn.datasets import load_iris
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split

data = load_iris()
X = data.data
y = data.target.reshape(-1, 1)

encoder = OneHotEncoder(sparse_output=False)
y = encoder.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)  # Fix 1: transform only, no refit

def fitness_fun(ga_instance, solution, solution_ind):
    num_neurons = int(solution[0])
    learning_rate = solution[1]

    model = tf.keras.Sequential([
        tf.keras.layers.Dense(num_neurons, activation='relu', input_shape=(4,)),
        tf.keras.layers.Dense(3, activation='softmax')
    ])

    optimizer = tf.keras.optimizers.Adam(learning_rate=learning_rate)
    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    model.fit(X_train, y_train, epochs=2, batch_size=8, verbose=0)

    loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
    return accuracy

gene_space = [range(5, 101), {'low': 0.0001, 'high': 0.1}]

ga_instance = pygad.GA(
    num_generations=3,
    num_parents_mating=2,
    fitness_func=fitness_fun,
    sol_per_pop=4,
    num_genes=2,
    gene_space=gene_space,
    mutation_type="random",       # Fix 2: enable mutation
    mutation_percent_genes=20
)

ga_instance.run()

solution, solution_fitness, solution_index = ga_instance.best_solution()

print(f"\n--- Best Parameters Found ---")
print(f"Optimal Neurons: {int(solution[0])}")
print(f"Optimal Learning Rate: {solution[1]:.4f}")
print(f"Best Accuracy Achieved: {solution_fitness * 100:.2f}%")