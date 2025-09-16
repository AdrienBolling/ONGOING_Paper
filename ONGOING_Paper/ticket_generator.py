ticket_probability_tree = {
    "brand": {
        "BrandA": {
            "probability": 0.28,
            "type": {
                "Type1": {
                    "probability": 0.45,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.5,
                            "component": {
                                "Rotor": {"probability": 0.6},
                                "PCB": {"probability": 0.4}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.3,
                            "component": {
                                "Bearing": {"probability": 0.5},
                                "Gear": {"probability": 0.5},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.2,
                            "component": {
                                "Pump": {"probability": 0.7},
                                "Joint": {"probability": 0.3},
                            },
                        },
                    },
                },
                "Type3": {
                    "probability": 0.35,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.5,
                            "component": {
                                "Rotor": {"probability": 0.3},
                                "PCB": {"probability": 0.4},
                                "Wiring": {"probability": 0.3}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.3,
                            "component": {
                                "Bearing": {"probability": 0.5},
                                "Gear": {"probability": 0.5},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.2,
                            "component": {
                                "Pump": {"probability": 0.6},
                                "Joint": {"probability": 0.4}
                            },
                        },
                    },
                },
                "Type6": {
                    "probability": 0.20,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.30,
                            "component": {
                                "Inverter": {"probability": 0.30},
                                "PCB": {"probability": 0.25},
                                "Wiring": {"probability": 0.25},
                                "Sensor": {"probability": 0.20},
                            },
                        },
                        "Mechanical": {
                            "probability": 0.25,
                            "component": {
                                "Actuator": {"probability": 0.35},
                                "Bearing": {"probability": 0.25},
                                "Gear": {"probability": 0.25},
                                "Coupling": {"probability": 0.15},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.40},
                                "Calibration": {"probability": 0.30},
                                "Config": {"probability": 0.30},
                            },
                        },
                        "Thermal": {
                            "probability": 0.15,
                            "component": {
                                "CoolingFan": {"probability": 0.50},
                                "HeatSink": {"probability": 0.30},
                                "ThermalSensor": {"probability": 0.20},
                            },
                        },
                        "Optical": {
                            "probability": 0.10,
                            "component": {
                                "Sensor": {"probability": 0.50},
                                "Lens": {"probability": 0.30},
                                "LaserDiode": {"probability": 0.20},
                            },
                        },
                    },
                },
            },
        },
        "BrandB": {
            "probability": 0.24,
            "type": {
                "Type2": {
                    "probability": 0.40,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.6,
                            "component": {
                                "Rotor": {"probability": 0.4},
                                "PCB": {"probability": 0.3},
                                "Wiring": {"probability": 0.3}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.4,
                            "component": {
                                "Bearing": {"probability": 0.6},
                                "Gear": {"probability": 0.4},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.0,
                            "component": {}
                        },
                    },
                },
                "Type5": {
                    "probability": 0.35,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.45,
                            "component": {
                                "Inverter": {"probability": 0.35},
                                "PCB": {"probability": 0.25},
                                "Wiring": {"probability": 0.20},
                                "Sensor": {"probability": 0.20}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.25,
                            "component": {
                                "Bearing": {"probability": 0.40},
                                "Belt": {"probability": 0.35},
                                "Pulley": {"probability": 0.25},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.50},
                                "Config": {"probability": 0.30},
                                "HMI": {"probability": 0.20},
                            },
                        },
                        "Thermal": {
                            "probability": 0.10,
                            "component": {
                                "CoolingFan": {"probability": 0.50},
                                "HeatSink": {"probability": 0.30},
                                "ThermalSensor": {"probability": 0.20},
                            },
                        },
                    },
                },
                "Type1": {
                    "probability": 0.25,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.5,
                            "component": {
                                "Rotor": {"probability": 0.6},
                                "PCB": {"probability": 0.4}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.3,
                            "component": {
                                "Bearing": {"probability": 0.5},
                                "Gear": {"probability": 0.5},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.2,
                            "component": {
                                "Pump": {"probability": 0.7},
                                "Joint": {"probability": 0.3},
                            },
                        },
                    },
                },
            },
        },
        "BrandC": {
            "probability": 0.20,
            "type": {
                "Type4": {
                    "probability": 0.50,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.20,
                            "component": {
                                "MotorDriver": {"probability": 0.3},
                                "PCB": {"probability": 0.3},
                                "Wiring": {"probability": 0.2},
                                "PowerSupply": {"probability": 0.2},
                            },
                        },
                        "Mechanical": {
                            "probability": 0.20,
                            "component": {
                                "Bearing": {"probability": 0.3},
                                "Gear": {"probability": 0.3},
                                "Actuator": {"probability": 0.4},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.10,
                            "component": {
                                "Valve": {"probability": 0.4},
                                "Pump": {"probability": 0.4},
                                "Seal": {"probability": 0.2},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.4},
                                "Calibration": {"probability": 0.3},
                                "Config": {"probability": 0.3},
                            },
                        },
                        "Thermal": {
                            "probability": 0.20,
                            "component": {
                                "CoolingFan": {"probability": 0.5},
                                "HeatSink": {"probability": 0.3},
                                "ThermalSensor": {"probability": 0.2},
                            },
                        },
                        "Optical": {
                            "probability": 0.10,
                            "component": {
                                "Sensor": {"probability": 0.5},
                                "Lens": {"probability": 0.3},
                                "LaserDiode": {"probability": 0.2},
                            },
                        },
                    },
                },
                "Type2": {
                    "probability": 0.30,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.6,
                            "component": {
                                "Rotor": {"probability": 0.4},
                                "PCB": {"probability": 0.3},
                                "Wiring": {"probability": 0.3}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.4,
                            "component": {
                                "Bearing": {"probability": 0.6},
                                "Gear": {"probability": 0.4},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.0,
                            "component": {}
                        },
                    },
                },
                "Type5": {
                    "probability": 0.20,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.45,
                            "component": {
                                "Inverter": {"probability": 0.35},
                                "PCB": {"probability": 0.25},
                                "Wiring": {"probability": 0.20},
                                "Sensor": {"probability": 0.20}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.25,
                            "component": {
                                "Bearing": {"probability": 0.40},
                                "Belt": {"probability": 0.35},
                                "Pulley": {"probability": 0.25},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.50},
                                "Config": {"probability": 0.30},
                                "HMI": {"probability": 0.20},
                            },
                        },
                        "Thermal": {
                            "probability": 0.10,
                            "component": {
                                "CoolingFan": {"probability": 0.50},
                                "HeatSink": {"probability": 0.30},
                                "ThermalSensor": {"probability": 0.20},
                            },
                        },
                    },
                },
            },
        },
        "BrandD": {
            "probability": 0.14,
            "type": {
                "Type3": {
                    "probability": 0.60,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.5,
                            "component": {
                                "Rotor": {"probability": 0.3},
                                "PCB": {"probability": 0.4},
                                "Wiring": {"probability": 0.3}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.3,
                            "component": {
                                "Bearing": {"probability": 0.5},
                                "Gear": {"probability": 0.5},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.2,
                            "component": {
                                "Pump": {"probability": 0.6},
                                "Joint": {"probability": 0.4}
                            },
                        },
                    },
                },
                "Type6": {
                    "probability": 0.40,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.30,
                            "component": {
                                "Inverter": {"probability": 0.30},
                                "PCB": {"probability": 0.25},
                                "Wiring": {"probability": 0.25},
                                "Sensor": {"probability": 0.20},
                            },
                        },
                        "Mechanical": {
                            "probability": 0.25,
                            "component": {
                                "Actuator": {"probability": 0.35},
                                "Bearing": {"probability": 0.25},
                                "Gear": {"probability": 0.25},
                                "Coupling": {"probability": 0.15},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.40},
                                "Calibration": {"probability": 0.30},
                                "Config": {"probability": 0.30},
                            },
                        },
                        "Thermal": {
                            "probability": 0.15,
                            "component": {
                                "CoolingFan": {"probability": 0.50},
                                "HeatSink": {"probability": 0.30},
                                "ThermalSensor": {"probability": 0.20},
                            },
                        },
                        "Optical": {
                            "probability": 0.10,
                            "component": {
                                "Sensor": {"probability": 0.50},
                                "Lens": {"probability": 0.30},
                                "LaserDiode": {"probability": 0.20},
                            },
                        },
                    },
                },
            },
        },
        "BrandE": {
            "probability": 0.14,
            "type": {
                "Type6": {
                    "probability": 0.50,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.30,
                            "component": {
                                "Inverter": {"probability": 0.30},
                                "PCB": {"probability": 0.25},
                                "Wiring": {"probability": 0.25},
                                "Sensor": {"probability": 0.20},
                            },
                        },
                        "Mechanical": {
                            "probability": 0.25,
                            "component": {
                                "Actuator": {"probability": 0.35},
                                "Bearing": {"probability": 0.25},
                                "Gear": {"probability": 0.25},
                                "Coupling": {"probability": 0.15},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.40},
                                "Calibration": {"probability": 0.30},
                                "Config": {"probability": 0.30},
                            },
                        },
                        "Thermal": {
                            "probability": 0.15,
                            "component": {
                                "CoolingFan": {"probability": 0.50},
                                "HeatSink": {"probability": 0.30},
                                "ThermalSensor": {"probability": 0.20},
                            },
                        },
                        "Optical": {
                            "probability": 0.10,
                            "component": {
                                "Sensor": {"probability": 0.50},
                                "Lens": {"probability": 0.30},
                                "LaserDiode": {"probability": 0.20},
                            },
                        },
                    },
                },
                "Type4": {
                    "probability": 0.30,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.20,
                            "component": {
                                "MotorDriver": {"probability": 0.3},
                                "PCB": {"probability": 0.3},
                                "Wiring": {"probability": 0.2},
                                "PowerSupply": {"probability": 0.2},
                            },
                        },
                        "Mechanical": {
                            "probability": 0.20,
                            "component": {
                                "Bearing": {"probability": 0.3},
                                "Gear": {"probability": 0.3},
                                "Actuator": {"probability": 0.4},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.10,
                            "component": {
                                "Valve": {"probability": 0.4},
                                "Pump": {"probability": 0.4},
                                "Seal": {"probability": 0.2},
                            },
                        },
                        "Software": {
                            "probability": 0.20,
                            "component": {
                                "Firmware": {"probability": 0.4},
                                "Calibration": {"probability": 0.3},
                                "Config": {"probability": 0.3},
                            },
                        },
                        "Thermal": {
                            "probability": 0.20,
                            "component": {
                                "CoolingFan": {"probability": 0.5},
                                "HeatSink": {"probability": 0.3},
                                "ThermalSensor": {"probability": 0.2},
                            },
                        },
                        "Optical": {
                            "probability": 0.10,
                            "component": {
                                "Sensor": {"probability": 0.5},
                                "Lens": {"probability": 0.3},
                                "LaserDiode": {"probability": 0.2},
                            },
                        },
                    },
                },
                "Type1": {
                    "probability": 0.20,
                    "failure_type": {
                        "Electrical": {
                            "probability": 0.5,
                            "component": {
                                "Rotor": {"probability": 0.6},
                                "PCB": {"probability": 0.4}
                            },
                        },
                        "Mechanical": {
                            "probability": 0.3,
                            "component": {
                                "Bearing": {"probability": 0.5},
                                "Gear": {"probability": 0.5},
                            },
                        },
                        "Hydraulic": {
                            "probability": 0.2,
                            "component": {
                                "Pump": {"probability": 0.7},
                                "Joint": {"probability": 0.3},
                            },
                        },
                    },
                },
            },
        },
    },
    "priority": {
        "Low": 0.5,
        "Medium": 0.3,
        "High": 0.2
    },
}

                
                
# This dictionary represents a hierarchical probability tree for generating synthetic ticket data.
# Each level of the tree corresponds to a different attribute of the ticket, with associated probabilities.
# The structure allows for the generation of tickets with realistic distributions of brands, types, failure types, components, and priorities.

# The probabilities at each level sum to 1, ensuring valid probability distributions.

# Example usage:
# To generate a ticket, one would traverse the tree starting from the "brand" level,
# selecting options based on their probabilities until reaching the "component" level.

import random

def flatten_record(data: dict) -> dict:
    """
    Flatten a record shaped like:
    {
        "<Brand>": {
            "type": {
                "<Type>": {
                    "failure_type": {
                        "<FailureType>": { ...leaf_fields }
                    }
                }
            }
        },
        ...other top-level metadata (e.g., "priority": "High")
    }

    Returns:
    {
        "brand": "<Brand>",
        "type": "<Type>",
        "failure_type": "<FailureType>",
        ...leaf_fields (keys lowercased),
        ...top-level metadata (keys lowercased)
    }
    """
    if not isinstance(data, dict):
        raise TypeError("data must be a dict")

    # Find the brand block: the top-level key whose value is a dict containing 'type'
    brand = None
    brand_block = None
    for k, v in data.items():
        if isinstance(v, dict) and "type" in v:
            brand = k
            brand_block = v
            break
    if brand_block is None:
        raise ValueError("No brand block found (a top-level dict value containing a 'type' key).")

    # Extract type (expects exactly one type key)
    type_map = brand_block.get("type")
    if not isinstance(type_map, dict) or len(type_map) != 1:
        raise ValueError("'type' must map to exactly one entry.")
    (type_name, after_type) = next(iter(type_map.items()))
    if not isinstance(after_type, dict):
        raise ValueError("The value under the type must be a dict.")

    # Extract failure_type (expects exactly one failure_type key)
    failure_map = after_type.get("failure_type")
    if not isinstance(failure_map, dict) or len(failure_map) != 1:
        raise ValueError("'failure_type' must map to exactly one entry.")
    (failure_name, leaf) = next(iter(failure_map.items()))
    if not isinstance(leaf, dict):
        raise ValueError("The leaf under the failure type must be a dict of fields.")

    out = {
        "brand": brand,
        "type": type_name,
        "failure_type": failure_name,
    }

    # Merge leaf fields (lowercase keys)
    out.update({str(k).lower(): v for k, v in leaf.items()})

    # Merge top-level metadata (non-dict values, lowercase keys)
    for k, v in data.items():
        if k == brand:
            continue
        if not isinstance(v, dict):
            out[str(k).lower()] = v

    out["component"] = list(out["component"].keys())[0]
    return out

def sample_ticket():
    def sample_from_tree(tree):
        if "probability" in tree:
            return None  # Leaf node reached

        choices = list(tree.keys())
        probabilities = [tree[choice]["probability"] for choice in choices]
        total = sum(probabilities)
        probabilities = [p / total for p in probabilities]  # Normalize

        selected = random.choices(choices, weights=probabilities, k=1)[0]
        result = {selected: {}}

        for key in tree[selected]:
            if key != "probability":
                subtree = tree[selected][key]
                sampled_subtree = sample_from_tree(subtree)
                if sampled_subtree is not None:
                    result[selected][key] = sampled_subtree

        return result

    ticket = {}
    ticket.update(sample_from_tree(ticket_probability_tree["brand"]))
    ticket["priority"] = random.choices(
        list(ticket_probability_tree["priority"].keys()),
        weights=list(ticket_probability_tree["priority"].values()),
        k=1
    )[0]
    
    # Flatten the nested dictionary structure for easier access
    # Example: {'BrandA': {'type': {'Type1': {'failure_type': {'Electrical': {'component': 'Rotor'}}}}}, 'priority': 'High'}
    # Will be flattened to {'brand': 'BrandA', 'type': 'Type1', 'failure_type': 'Electrical', 'component': 'Rotor', 'priority': 'High'}

    return flatten_record(ticket)

# Example of generating a synthetic ticket
if __name__ == "__main__":
    synthetic_ticket = sample_ticket()
    print(synthetic_ticket)
