import numpy as np
import matplotlib.pyplot as plt

#Variables (change me!)
initialMutantCount = 50
initialWTCount = 50
nGenerations = 100
selectionCoefficient = 0 #Default is zero, positive=advantageous, negative=not advantageous

def main():
  makeGraph(makeBranch())


def makeBranch():
  generation = np.full((nGenerations,2), np.nan)
  generation[0,0]=initialMutantCount
  generation[0,1]=initialWTCount
  rng = np.random.default_rng()
  for i in range(nGenerations-1):
    currentMutantCount=generation[i,0]
    generation[i+1,0]=rng.poisson(currentMutantCount*(1+selectionCoefficient))
    currentWTCount=generation[i,1]
    generation[i+1,1]=rng.poisson(currentWTCount)
  return generation

def makeGraph(generation):
  x=np.arange(nGenerations)
  plt.plot(x,generation[:,0], label="Mutant")
  plt.plot(x,generation[:,1], label="WT")
  plt.xlabel("Generation")
  plt.ylabel("Number of individuals")
  plt.legend()
  plt.show()
  

if __name__ == "__main__":
  main()
