import random
import matplotlib.pyplot as plt


class Bacterium:
    """Represents a single bacterium with a trait for antibiotic resistance."""
    def __init__(self, resistant):
        self.resistant = resistant


def bacterium_list():
    """Generates the initial population of 1,000 bacteria.

    Returns:
        list[Bacterium]: A list containing 1 resistant bacterium and 999
        susceptible bacteria.
    """
    bacterium = []
    bacterium.append(Bacterium(resistant=True))
    for _ in range(999):
        bacterium.append(Bacterium(resistant=False))
    return bacterium


def apply_selection(population):
    """Simulates antibiotic exposure by determining which bacteria survive.
       Resistant bacteria have a 95% survival chance, while susceptible
       bacteria have a 15% survival chance.

    Args:
        population (list[Bacterium]): The current list of bacteria.

    Returns:
        list[Bacterium]: The filtered list of bacteria that survived selection.
    """
    survivors = []
    for bacterium in population:
        threshold = 0.95 if bacterium.resistant else 0.15
        if random.random() < threshold:
            survivors.append(bacterium)
    return survivors


def repopulate(survivors, target_population=1000):
    """Scales the surviving population back up to the target size while
       maintaining the ratio of resistant to susceptible bacteria.

    Args:
        survivors (list[Bacterium]): The list of bacteria that survived
          selection.
        target_population (int, optional): Total size of the new population.
          Defaults to 1000.

    Returns:
        list[Bacterium]: A new population list scaled to target_population size,
        or an empty list if no survivors remain.
    """
    if not survivors:
        return []
    resistant_count = sum(1 for b in survivors if b.resistant)
    total_survivors = len(survivors)
    resistant_ratio = resistant_count / total_survivors
    new_resistant_count = round(resistant_ratio * target_population)
    new_susceptible_count = target_population - new_resistant_count
    new_population = []
    for _ in range(new_resistant_count):
        new_population.append(Bacterium(resistant=True))
    for _ in range(new_susceptible_count):
        new_population.append(Bacterium(resistant=False))
    return new_population


def run_simulation(generations=30):
    """Runs the bacteria evolutionary simulation over a set number of generations.

    Args:
        generations (int): The number of generations to simulate. Defaults to 30.

    Returns:
        list[float]: A list of resistant bacteria percentages (0 to 100) recorded
                     at each generation.
    """
    population = bacterium_list()

    initial_resistant = sum(1 for b in population if b.resistant)
    history = [(initial_resistant / len(population)) * 100]

    for _ in range(generations):
        survivors = apply_selection(population)
        if not survivors:
            history.append(0.0)
            population = []
            continue
        population = repopulate(survivors)
        resistant_count = sum(1 for b in population if b.resistant)
        resistant_pct = (resistant_count / len(population)) * 100
        history.append(resistant_pct)

    return history


def plot_results(history):
    """Plots the percentage of resistant bacteria over generations.

    Args:
        history (list[float]): List of resistant percentages per generation.
    """
    generations = list(range(len(history)))

    plt.figure(figsize=(8, 5))

  
    plt.plot(
        generations,
        history,
        marker="o",
        linewidth=2,
        color="crimson",
        label="Resistant %",
    )

    plt.xlabel("Generation")
    plt.ylabel("Resistant Bacteria (%)")
    plt.title("Antibiotic Resistance Natural Selection Over Time")
    plt.ylim(0, 105)  
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()

    plt.savefig("resistance_curve.png", dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    history = run_simulation(generations=30)

    plot_results(history)