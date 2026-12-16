# Third-party
import brian2 as b2

# Local
from cxsystem2.neurodynlib.neuron_models import PointNeuron

# ruff: noqa: RUF012
# These test are generated with Mistral AI.  

class TestablePointNeuron(PointNeuron):
    """Concrete subclass for testing PointNeuron with custom __init__ parameters."""

    neuron_model_defns = {"I_NEURON_MODEL": "gL*(EL-vm)"}
    default_neuron_parameters = {
        "EL": -70 * b2.mV,
        "V_res": -65 * b2.mV,
        "VT": -50 * b2.mV,
        "gL": 100 * b2.nS,
        "C": 800 * b2.pF,
        "refractory_period": 2.0 * b2.ms,
    }


class TestPointNeuronInit:
    """Tests for PointNeuron.__init__ method."""

    def test_default_compartment_is_soma(self):
        """Test that default compartment is 'soma'."""
        neuron = TestablePointNeuron()
        assert neuron.compartment == "soma"
        assert neuron.compartment_type == "soma"

    def test_custom_compartment_is_dendrite(self):
        """Test that non-soma compartments are classified as dendrites."""
        neuron = TestablePointNeuron(compartment="a2")
        assert neuron.compartment == "a2"
        assert neuron.compartment_type == "dendrite"

    def test_is_pyramidal_false(self):
        """Test initialization with is_pyramidal=False."""
        neuron = TestablePointNeuron(is_pyramidal=False)
        assert neuron.is_pyramidal is False

    def test_is_pyramidal_true_soma(self):
        """Test initialization with is_pyramidal=True and soma compartment."""
        neuron = TestablePointNeuron(is_pyramidal=True, compartment="soma")
        assert neuron.is_pyramidal is True
        assert neuron.compartment_type == "soma"

    def test_default_threshold_condition(self):
        """Test that default threshold condition is set."""
        neuron = TestablePointNeuron()
        assert neuron.threshold_condition == "vm > VT"

    def test_default_reset_statements(self):
        """Test that default reset statements are set."""
        neuron = TestablePointNeuron()
        assert neuron.reset_statements == "vm = V_res"

    def test_default_integration_method(self):
        """Test that default integration method is 'euler'."""
        neuron = TestablePointNeuron()
        assert neuron.integration_method == "euler"

    def test_default_initial_values(self):
        """Test that default initial values are set."""
        neuron = TestablePointNeuron()
        assert neuron.initial_values == {"vm": "EL"}

    def test_default_states_to_monitor(self):
        """Test that default states to monitor are set."""
        neuron = TestablePointNeuron()
        assert neuron.states_to_monitor == ["vm"]


class TestPointNeuronMembraneEquation:
    """Tests for PointNeuron.get_membrane_equation method."""

    def test_returns_string_by_default(self):
        """Test that method returns a string by default."""
        neuron = TestablePointNeuron()
        result = neuron.get_membrane_equation()
        assert isinstance(result, str)

    def test_returns_equations_object(self):
        """Test that method returns b2.Equations when return_string=False."""
        neuron = TestablePointNeuron()
        result = neuron.get_membrane_equation(return_string=False)
        assert isinstance(result, b2.Equations)

    def test_contains_vm_derivative(self):
        """Test that membrane equation contains dvm/dt."""
        neuron = TestablePointNeuron()
        result = neuron.get_membrane_equation()
        assert "dvm/dt" in result

    def test_contains_neuron_model_current(self):
        """Test that membrane equation contains the neuron model current."""
        neuron = TestablePointNeuron()
        result = neuron.get_membrane_equation()
        assert "gL*(EL-vm)" in result

    def test_substitute_ad_hoc_overrides(self):
        """Test that ad-hoc substitutions override model definitions."""
        neuron = TestablePointNeuron()
        ad_hoc = {"I_NEURON_MODEL": "custom_current"}
        result = neuron.get_membrane_equation(substitute_ad_hoc=ad_hoc)
        assert "custom_current" in result


class TestPointNeuronParameterMethods:
    """Tests for parameter-related methods."""

    def test_get_parameter_names_returns_keys(self):
        """Test that get_parameter_names returns dictionary keys."""
        neuron = TestablePointNeuron()
        names = neuron.get_parameter_names()
        assert isinstance(names, type(neuron.default_neuron_parameters.keys()))

    def test_get_neuron_parameters_returns_dict(self):
        """Test that get_neuron_parameters returns a dict."""
        neuron = TestablePointNeuron()
        params = neuron.get_neuron_parameters()
        assert isinstance(params, dict)

    def test_set_neuron_parameters_updates(self):
        """Test that set_neuron_parameters updates the parameters dict."""
        neuron = TestablePointNeuron()
        neuron.set_neuron_parameters(EL=-60 * b2.mV)
        assert neuron.neuron_parameters["EL"] == -60 * b2.mV


class TestPointNeuronGetterMethods:
    """Tests for getter methods."""

    def test_get_reset_statements(self):
        """Test get_reset_statements returns a string."""
        neuron = TestablePointNeuron()
        result = neuron.get_reset_statements()
        assert isinstance(result, str)

    def test_get_threshold_condition(self):
        """Test get_threshold_condition returns a string."""
        neuron = TestablePointNeuron()
        result = neuron.get_threshold_condition()
        assert isinstance(result, str)

    def test_get_states_to_monitor(self):
        """Test get_states_to_monitor returns a list."""
        neuron = TestablePointNeuron()
        result = neuron.get_states_to_monitor()
        assert isinstance(result, list)


class TestPointNeuronModelDefinitionMethods:
    """Tests for model definition methods."""

    def test_set_model_definition(self):
        """Test set_model_definition sets a placeholder value."""
        neuron = TestablePointNeuron()
        neuron.set_model_definition("I_NEURON_MODEL", "gL*(EL-vm)")
        assert neuron.full_model_defns["I_NEURON_MODEL"] == "gL*(EL-vm)"

    def test_add_model_definition_new_key(self):
        """Test add_model_definition adds to an empty placeholder."""
        neuron = TestablePointNeuron()
        neuron.add_model_definition("CUSTOM_PLACEHOLDER", "+ test")
        assert neuron.full_model_defns["CUSTOM_PLACEHOLDER"] == "+ test"


class TestPointNeuronAddHomeostaticScaling:
    """Tests for PointNeuron.add_homeostatic_scaling method."""

    def test_adds_homeostatic_parameters(self):
        """Test that homeostatic parameters are added to neuron_parameters."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        params = neuron.get_neuron_parameters()
        for key in ("tau_ca", "ca_jump", "epsilon_homeo", "ca_target", "h_max"):
            assert key in params

    def test_default_parameter_values(self):
        """Test that default homeostatic parameter values are stored."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        params = neuron.get_neuron_parameters()
        assert params["tau_ca"] == 500 * b2.ms
        assert params["ca_jump"] == 1.0
        assert params["epsilon_homeo"] == 0.05 / b2.second
        assert params["h_max"] == 2.0

    def test_ca_target_derived_from_r_target(self):
        """Test ca_target = ca_jump * tau_ca * r_target (default: 6.0)."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        assert neuron.get_neuron_parameters()["ca_target"] == 6.0

    def test_ca_target_custom_values(self):
        """Test ca_target with custom tau_ca, ca_jump and r_target."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling(
            tau_ca=1 * b2.second, ca_jump=2.0, r_target=10 * b2.Hz
        )
        assert neuron.get_neuron_parameters()["ca_target"] == 20.0

    def test_calling_twice_raises_assertion(self):
        """Test that attaching homeostatic scaling twice raises AssertionError."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        try:
            neuron.add_homeostatic_scaling()
            raised = False
        except AssertionError:
            raised = True
        assert raised

    def test_homeo_equations_in_membrane_equation(self):
        """Test that membrane equation contains the homeostatic equations."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        eqs = neuron.get_membrane_equation()
        assert "dca/dt" in eqs
        assert "dh_homeo/dt" in eqs
        assert "ca_target" in eqs

    def test_reset_statements_extended(self):
        """Test that reset statements contain calcium jump and h_homeo clamp."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        reset = neuron.get_reset_statements()
        assert "ca += ca_jump" in reset
        assert "h_homeo = clip(h_homeo, -h_max, h_max)" in reset
        assert reset.startswith("vm = V_res")

    def test_initial_values_extended(self):
        """Test that initial values for ca, h_homeo and ca_target are set."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        iv = neuron.get_initial_values()
        assert iv["ca"] == 0.0
        assert iv["h_homeo"] == 0.0
        assert iv["ca_target"] == 6.0
        assert iv["vm"] == "EL"

    def test_parameter_units_updated(self):
        """Test that units for the new parameters are registered."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        units = neuron.parameter_units
        assert units["tau_ca"] == b2.second
        assert units["epsilon_homeo"] == 1 / b2.second

    def test_neuron_group_runs_with_homeostat(self):
        """Functional test: a NeuronGroup with the homeostat compiles and runs."""
        neuron = TestablePointNeuron()
        neuron.add_homeostatic_scaling()
        group = neuron.make_neuron_group(1)
        b2.run(10 * b2.ms)
        assert group is not None

