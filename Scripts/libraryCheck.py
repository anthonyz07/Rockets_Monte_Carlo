import sys
import os
from importlib.metadata import distributions #alternative to pkg_resources
import re
from packaging.version import Version
from paths import get_cwd

def readcsv(file_name):
    with open(file_name, "r", encoding="utf-8-sig") as f:
        raw_string = f.read()
        lines = raw_string.split("\n")
        raw_data = []
        for line in lines:
            row = line.split(",")
            raw_data.append(row)
        raw_data.pop(len(raw_data) - 1)
    return raw_data #returns array within array i.e. [[a,b], [c,d]]

#convert package name to standard form (lowercase, etc)
def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()

def versionCheck():
    currentVersion = sys.version_info[:2]
    targetVersion = (3, 12)#python version 3.12 or newer is ideal

    #if currentVersion >= targetVersion, user has the correct version installed
    #otherwise, print error message
    if currentVersion < targetVersion:
        print(f"Error: environment has python version {currentVersion[0]}.{currentVersion[1]}")
        #currentVersion[0].currentVersion[1] -> 3.12 

        print("Fix: conda create -n env_name python=3.12; conda activate env_name")
        return False

    return True


def libraryCheck(csvFileName = "libraries.csv"):

    #build path using get_cwd() method from paths.py
    csvPath = os.path.join(get_cwd(), "Scripts", csvFileName)

    installedDict = {}
    expectedDict = {}

    isInstalled = True

    for package in distributions():

        #if package doesn't have a name, skip
        #prevents normalize method from returning TypeError if name is None
        if not package.name:
            continue

        #print all currently installed libraries and their versions
        print(f"{normalize(package.name)} {package.version}")#package-name version: 1.1.1

        #put package.name and package.version into dictionary 
        installedDict[normalize(package.name)] = package.version

    #convert expectedArr to dictionary format
    for pair in readcsv(csvPath):
        expectedDict.setdefault(normalize(pair[0]), pair[1])


    for library, version in expectedDict.items():

        #if dict does not contain the key
        if library not in installedDict:
            print(f"Error: {library} not installed")
            print(f"Fix: pip install {library}")
            isInstalled = False
        else:#dict DOES contain the key, but wrong version
            if Version(installedDict[library]) < Version(version):
                print(f"Error: {library} is version {installedDict[library]}. Please update to {version} or newer")
                print(f"Fix: pip install --upgrade {library}")
                isInstalled = False
    return isInstalled

#test
if __name__ == "__main__":
    pythonOk = versionCheck()
    libsOk = libraryCheck()
    if not (pythonOk and libsOk):
        sys.exit(1)
              

