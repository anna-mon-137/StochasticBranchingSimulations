import random
import numpy as np
import matplotlib.pyplot as plt

#Variables (change me!)
initialMutantCount = 50
populationSize = 100
replicates=10
nGenerations = 100
selectionCoefficient = 0 #Default is zero, positive=advantageous, negative=not advantageous

def main():
  allBranches=np.zeros((replicates, nGenerations))
  for i in range(replicates):
    allBranches[i]=makeBranch()
  makeGraph(allBranches)


def makeBranch():
  generation = np.full(nGenerations, np.nan)
  generation[0]=initialMutantCount
  for i in range(nGenerations-1):
    currentMutantCount=generation[i]
    mutantProportion = currentMutantCount/populationSize
    probabilityWithSelection = (mutantProportion*(1+selectionCoefficient))/((mutantProportion*(1+selectionCoefficient))+1-mutantProportion)
    probabilityWithSelection=np.clip(probabilityWithSelection,0.0,1.0) # needed to resolve rounding error 
    generation[i+1]=random.binomialvariate(n=populationSize, p=probabilityWithSelection)
  return generation

def makeGraph(allBranches):
  x=np.arange(nGenerations)
  for branch in allBranches:
    plt.plot(x,branch)
  plt.xlabel("Generation")
  plt.ylabel("% mutant")
  plt.show()
  

if __name__ == "__main__":
  main()
