from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

fm = FLAMAFeatureModel("coffee-machine.uvl")
print(fm.estimated_number_of_configurations())
print(fm.configurations_number())
print(fm.core_features())
print(fm.dead_features())
print(fm.false_optional_features())
