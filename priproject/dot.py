from typing import List
def max_sum_of_subarrays(arr: List[int], k: int) -> int:
    """
    You are given an array of integers `arr` and an integer `k`. Your task is to
    find the maximum sum of any subarray of size `k` in the array. A subarray is a
    contiguous part of the array. As a reminder, your code has to be in python
    """
    if not arr or k <= 0 or k > len(arr):
        return 0
    # Calculate the sum of the first window of size k
    max_sum = window_sum = sum(arr[:k])
    # Slide the window from start to end of the array
    for i in range(k, len(arr)):
        # Slide the window by subtracting the element going out and adding the element coming in
        window_sum += arr[i] - arr[i - k]
        # Update the maximum sum if the current window sum is greater
        max_sum = max(max_sum, window_sum)
    return max_sum

# Example assert
assert max_sum_of_subarrays([1, 4, 2, 10, 23, 3, 1, 0, 20], 4) == 39

print(max_sum_of_subarrays([1, 4, 2, 10, 23, 3, 1, 0, 20], 4))

def add(a,b):
    return a+b
    print("hello world")

def sub(a,b):
    return a-b
    print("hello world")

def mul(a,b):
    return a*b
    print("hello world")

def div(a,b):
    return a/b
    print("hello world")

def mod(a,b):
    return a%b
    print("hello world")

def pow(a,b):
    return a**b
    print("hello world")

def sqrt(a):
    return a**0.5
    print("hello world")

def factorial(a):
    if a == 0:
        return 1
    else:
        return a * factorial(a-1)
    print("hello world")

def fibonacci(a):
    if a == 0:
        return 0
    elif a == 1:
        return 1
    else:
        return fibonacci(a-1) + fibonacci(a-2)
    print("hello world")

def prime(a):
    if a < 2:
        return False
    for i in range(2, int(a**0.5) + 1):
        if a % i == 0:
            return False
    return True
    print("hello world")

def even(a):
    if a % 2 == 0:
        return True
    else:
        return False
    print("hello world")

def odd(a):
    if a % 2 != 0:
        return True
    else:
        return False
    print("hello world")

def reverse(a):
    return a[::-1]
    print("hello world")

def palindrome(a):
    if a == a[::-1]:
        return True
    else:
        return False
    print("hello world")

def max(a,b):
    if a > b:
        return a
    else:
        return b
    print("hello world")

def min(a,b):
    if a < b:
        return a
    else:
        return b
    print("hello world")

def sum_of_digits(a):
    return sum(int(digit) for digit in str(a))
    print("hello world")

def sum_of_list(a):
    return sum(a)
    print("hello world")

def average_of_list(a):
    return sum(a)/len(a)
    print("hello world")

def reverse_list(a):
    return a[::-1]
    print("hello world")

    if __name__ == "__main__":
        print("hello world")
        print(add(1,2))
        print(sub(1,2))
        print(mul(1,2))
        print(div(1,2))
        print(mod(1,2))
        print(pow(1,2))
        print(sqrt(1))
        print(factorial(1))
        print(fibonacci(1))
        print(prime(1))
        print(even(1))
        print(odd(1))
        print(reverse(1))
        print(palindrome(1))
        print(max(1,2))
        print(min(1,2))
        print(sum_of_digits(1))
        print(sum_of_list([1,2,3]))
        print(average_of_list([1,2,3]))
        print(reverse_list([1,2,3]))

        else:
            print("hello world")
            print(add(1,2))
            print(sub(1,2))
            print(mul(1,2))
            print(div(1,2))
            print(mod(1,2))
            print(pow(1,2))
            print(sqrt(1))
            print(factorial(1))
            print(fibonacci(1))
            print(prime(1))
            print(even(1))
            print(odd(1))
            print(reverse(1))
            print(palindrome(1))
            print(max(1,2))
            print(min(1,2))
            print(sum_of_digits(1))
            print(sum_of_list([1,2,3]))
            print(average_of_list([1,2,3]))
            print(reverse_list([1,2,3]))

            for loop in range(10):
                print("hello world")
                print(add(1,2))
                print(sub(1,2))
                print(mul(1,2))
                print(div(1,2))
                print(mod(1,2))
                print(pow(1,2))
                print(sqrt(1))
                print(factorial(1))
                print(fibonacci(1))
                print(prime(1))
                print(even(1))
                print(odd(1))
                print(reverse(1))
                print(palindrome(1))
                print(max(1,2))
                print(min(1,2))
                print(sum_of_digits(1))
                print(sum_of_list([1,2,3]))
                print(average_of_list([1,2,3]))
                print(reverse_list([1,2,3]))

                while loop
                   print("hello world")
                    print(add(1,2))
                    print(sub(1,2))
                    print(mul(1,2))
                    print(div(1,2))
                    print(mod(1,2))
                    print(pow(1,2))
                    print(sqrt(1))
                    print(factorial(1))
                    print(fibonacci(1))
                    print(prime(1))
                    print(even(1))
                    print(odd(1))
                    print(reverse(1))
                    print(palindrome(1))
                    print(max(1,2))
                    print(min(1,2))
                    print(sum_of_digits(1))
                    print(sum_of_list([1,2,3]))
                    print(average_of_list([1,2,3]))
                    print(reverse_list([1,2,3]))

                    if loop == 5:
                        break
                        fast api
                        flask
                        django
                        fast api
                        flask
                        django

                        import imageio
import glob

anim_file = 'dcgan_results.gif'

with imageio.get_writer(anim_file, mode ='I') as writer:
  filenames = glob.glob('image*.png')
  filenames = sorted(filenames)
  last = -1
  for i, filename in enumerate(filenames):
    frame = 2*(i)
    if round(frame) &gt; round(last):
      last = frame
    else:
      continue
    image = imageio.imread(filename)
    writer.append_data(image)
  image = imageio.imread(filename)
  writer.append_data(image)
display.Image(filename = anim_file)

import imageio
import glob

anim_file = 'dcgan_results.gif'

with imageio.get_writer(anim_file, mode='I') as writer:
    filenames = glob.glob('image*.png')
    filenames = sorted(filenames)
    last = -1
    for i, filename in enumerate(filenames):
        frame = 2 * (i)
        if round(frame) > round(last):
            last = frame
        else:
            continue
        image = imageio.imread(filename)
        writer.append_data(image)
    image = imageio.imread(filename)
    writer.append_data(image)

display.Image(filename=anim_file)

fig, ax = plt.subplots(1, 2, figsize=(12, 4))

ax[0].scatter(X[:, 0], X[:, 1], c='lightgray', s=30)
ax[0].scatter(X[mask, 0], X[mask, 1], c=y[mask], cmap='viridis', s=60)
ax[0].set_title("Before propagation — few labels")

ax[1].scatter(X[:, 0], X[:, 1], c=y_pred, cmap='viridis', s=60)
ax[1].set_title("After propagation — all labeled")

plt.tight_layout()
plt.show()

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Convert labels to one-hot encoding
y = to_categorical(y)

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define the neural network architecture
model = Sequential([
    Dense(64, activation='relu', input_shape=(4,)),
    Dense(3, activation='softmax')
])

# Compile the model
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Train the model
history = model.fit(X_train, y_train, epochs=50, batch_size=16, validation_data=(X_test, y_test))

# Plot the training and validation accuracy
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.show()


# Evaluate the model on the test set
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Test Loss: {loss:.4f}")
print(f"Test Accuracy: {accuracy:.4f}")

# Make predictions on new data
new_data = np.array([[5.1, 3.5, 1.4, 0.2], [6.7, 3.0, 5.2, 2.3]])
predictions = model.predict(new_data)
print("Predictions:", predictions)

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# Generate synthetic data
X, y = make_moons(n_samples=1000, noise=0.2, random_state=42)

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create an SVM classifier with a linear kernel
svm_classifier = SVC(kernel='linear', C=1.0)

# Train the SVM classifier
svm_classifier.fit(X_train, y_train)

# Make predictions on the test set
y_pred = svm_classifier.predict(X_test)

# Calculate the accuracy of the classifier
accuracy = np.mean(y_pred == y_test)
print(f"Accuracy: {accuracy:.4f}")

# Plot the decision boundary
plt.figure(figsize=(8, 6))
plt.scatter(X_test[:, 0], X_test[:, 1], c=y_pred, cmap='viridis', s=20, edgecolors='k')
plt.title('SVM Decision Boundary')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.show()


# Plot the training and validation accuracy
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.show()

# Evaluate the model on the test set
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Test Loss: {loss:.4f}")
print(f"Test Accuracy: {accuracy:.4f}")

# Make predictions on new data
new_data = np.array([[5.1, 3.5, 1.4, 0.2], [6.7, 3.0, 5.2, 2.3]])
predictions = model.predict(new_data)
print("Predictions:", predictions)

import sklearn
print(sklearn.__version__)

import pandas as pd
print(pd.__version__)

import numpy as np
print(np.__version__)


import matplotlib
print(matplotlib.__version__)

import tensorflow
print(tensorflow.__version__)


import keras
print(keras.__version__)


import sklearn
print(sklearn.__version__)


if 