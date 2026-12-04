import pytest

import main as m

EXPECTED_ALL = ['ACD-QUANTUM',
 'Quantum-Discord-Bot',
 'Quantum-Synthetic-Intelligence-Cynefin-Solver',
 'QuantumAnnealer-Lab',
 'QuantumAstro-Lab',
 'QuantumBattery-Lab',
 'QuantumBiology-Lab',
 'QuantumChannel-Lab',
 'QuantumChaos-Lab',
 'QuantumChemistry-Lab',
 'QuantumCompiler-Lab',
 'QuantumControl-Lab',
 'QuantumDecoherence-Lab',
 'QuantumDiscrimination-Lab',
 'QuantumDots-Lab',
 'QuantumElectrodynamics-Lab',
 'QuantumEntanglement-Lab',
 'QuantumErrorCorrection-Lab',
 'QuantumErrorMitigation-Lab',
 'QuantumField-Lab',
 'QuantumGames-Lab',
 'QuantumHall-Lab',
 'QuantumInformation-Lab',
 'QuantumMachineLearning-Lab',
 'QuantumMagnetism-Lab',
 'QuantumMaterials-Lab',
 'QuantumMeasurement-Lab',
 'QuantumMemory-Lab',
 'QuantumMoney-Lab',
 'QuantumMonteCarlo-Lab',
 'QuantumOptics-Lab',
 'QuantumOracles-Lab',
 'QuantumPhaseEstimation-Lab',
 'QuantumPhaseTransition-Lab',
 'QuantumPhotonics-Lab',
 'QuantumRadar-Lab',
 'QuantumRandom-Lab',
 'QuantumRepeater-Lab',
 'QuantumReservoir-Lab',
 'QuantumScars-Lab',
 'QuantumSecretSharing-Lab',
 'QuantumSensor-Lab',
 'QuantumShor-Lab',
 'QuantumSimulation-Lab',
 'QuantumSpeedLimit-Lab',
 'QuantumTeleportation-Lab',
 'QuantumThermodynamics-Lab',
 'QuantumTomography-Lab',
 'QuantumTrajectories-Lab',
 'QuantumTransduction-Lab',
 'QuantumTunnel-X',
 'QuantumWalk-Lab',
 'QuantumZeno-Lab',
 'QAOA-Lab',
 'QEC-Fortress',
 'QKD-Lab',
 'VariationalQuantum-Lab',
 'AnalogueGravity-Lab',
 'BoseCondensate-Lab',
 'BosonSampling-Lab',
 'CavityQED-Lab',
 'DickeSuperradiance-Lab',
 'HubbardModel-Lab',
 'JosephsonJunction-Lab',
 'KibbleZurek-Lab',
 'LatticeGauge-Lab',
 'MagicState-Lab',
 'ManyBodyLocalization-Lab',
 'MeasurementBasedQC-Lab',
 'NeutralAtom-Lab',
 'NonHermitian-Lab',
 'Optomechanics-Lab',
 'SpinSqueezing-Lab',
 'SuperconductingQubit-Lab',
 'Superconductor-Lab',
 'Superfluid-Lab',
 'TensorNetwork-Lab',
 'TopologicalInsulator-Lab',
 'TopologicalQubit-Lab',
 'TrappedIon-Lab',
 'BellPair-Factory',
 'EntangleNet-Q',
 'MagChip-Q',
 'NanoBits-Q',
 'TeleportCargo-Sim',
 'TeleportNet-Router',
 'TimeCrystal-Q',
 'QuantumSearch-Lab',
 'QuantumSpinLiquid-Lab',
 'FloquetEngineering-Lab',
 'QuantumPolaron-Lab',
 'QuantumThermalization-Lab',
 'WeylSemimetal-Lab',
 'ExcitonPolariton-Lab',
 'SpinOrbitCoupling-Lab',
 'MoireMaterials-Lab',
 'WaveguideQED-Lab',
 'QuantumAmplitude-Lab',
 'QuantumCounting-Lab',
 'QuantumFourier-Lab',
 'QuantumLinearSystems-Lab',
 'QuantumSingularValue-Lab',
 'QuantumGradient-Lab',
 'QuantumKernel-Lab',
 'QuantumNeuralNetwork-Lab',
 'QuantumGenerative-Lab',
 'QuantumReinforcement-Lab',
 'SurfaceCode-Lab',
 'ColorCode-Lab',
 'LDPCCode-Lab',
 'BosonicCode-Lab',
 'CatQubit-Lab',
 'GKPQubit-Lab',
 'FaultTolerance-Lab',
 'MagicDistillation-Lab',
 'LatticeSurgery-Lab',
 'SyndromeDecoding-Lab',
 'SiliconSpinQubit-Lab',
 'DiamondNV-Lab',
 'RareEarthQubit-Lab',
 'MolecularQubit-Lab',
 'SuperconductingResonator-Lab',
 'PhononQubit-Lab',
 'RydbergAtom-Lab',
 'OpticalLattice-Lab',
 'ColdAtom-Lab',
 'LevitatedOptomechanics-Lab',
 'PhotonicChip-Lab',
 'SqueezedLight-Lab',
 'SinglePhotonSource-Lab',
 'QuantumInterconnect-Lab',
 'QuantumTransceiver-Lab',
 'SatelliteQKD-Lab',
 'FiberQKD-Lab',
 'QuantumInternet-Lab',
 'QuantumNetworkRouting-Lab',
 'QuantumClock-Lab',
 'QuantumGyroscope-Lab',
 'QuantumGravimeter-Lab',
 'QuantumMagnetometer-Lab',
 'QuantumElectrometer-Lab',
 'QuantumThermometer-Lab',
 'QuantumBarometer-Lab',
 'QuantumAccelerometer-Lab',
 'GhostImaging-Lab',
 'QuantumLidar-Lab',
 'QuantumSeismometer-Lab',
 'PostQuantumCrypto-Lab',
 'LatticeCrypto-Lab',
 'HashBasedSignature-Lab',
 'CodeBasedCrypto-Lab',
 'QuantumRandomBeacon-Lab',
 'QuantumBlockchain-Lab',
 'QuantumVoting-Lab',
 'QuantumAuction-Lab',
 'QuantumContract-Lab',
 'CryptoAgility-Lab',
 'QuantumLocalization-Lab',
 'QuantumPercolation-Lab',
 'QuantumCriticality-Lab',
 'QuantumQuench-Lab',
 'QuantumIsing-Lab',
 'QuantumSpinGlass-Lab',
 'QuantumFrustration-Lab',
 'EntanglementEntropy-Lab',
 'QuantumFisherInformation-Lab',
 'QuantumCramerRao-Lab',
 'QuantumVortex-Lab',
 'QuantumTurbulence-Lab',
 'WignerCrystal-Lab',
 'QuantumDroplet-Lab',
 'QuantumSupersolid-Lab',
 'QuantumRotor-Lab',
 'QuantumPendulum-Lab',
 'QuantumOscillator-Lab',
 'QuantumAnharmonic-Lab',
 'QuantumCosmology-Lab',
 'QuantumBlackHole-Lab',
 'QuantumHawking-Lab',
 'QuantumUnruh-Lab',
 'QuantumVacuum-Lab',
 'QuantumZeroPoint-Lab',
 'QuantumBarrier-Lab',
 'QuantumReflection-Lab',
 'QuantumInterference-Lab',
 'QuantumSuperposition-Lab',
 'QuantumPlasma-Lab',
 'QuantumQuery-Lab',
 'QuantumSpeedup-Lab',
 'QuantumComplexity-Lab',
 'QuantumStatePreparation-Lab',
 'QuantumPhaseSynthesis-Lab',
 'QuantumArithmetic-Lab',
 'QuantumModExp-Lab',
 'QuantumContinuedFraction-Lab',
 'QuantumEigenvalue-Lab',
 'QuantumEvolution-Lab',
 'QuantumTrotter-Lab',
 'QuantumQubitization-Lab',
 'QuantumBlockEncoding-Lab',
 'QuantumSignalProcessing-Lab',
 'QuantumAmplitudeLoading-Lab',
 'QuantumRAM-Lab',
 'QuantumCircuitDepth-Lab',
 'QuantumGateSynthesis-Lab',
 'QuantumBenchmarking-Lab',
 'QuantumPhaseGradient-Lab',
 'QuantumStabilizer-Lab',
 'QuantumDecoder-Lab',
 'QuantumFlagQubit-Lab',
 'QuantumLeakage-Lab',
 'QuantumCrosstalk-Lab',
 'QuantumNoiseModel-Lab',
 'QuantumThreshold-Lab',
 'QuantumOverhead-Lab',
 'QuantumConcatenatedCode-Lab',
 'QuantumSubsystemCode-Lab',
 'QuantumFloquetCode-Lab',
 'QuantumBeliefPropagation-Lab',
 'QuantumMatchingDecoder-Lab',
 'QuantumUnionFind-Lab',
 'QuantumFaultPath-Lab',
 'QuantumErrorFloor-Lab',
 'QuantumReadout-Lab',
 'QuantumAmplifier-Lab',
 'QuantumCryostat-Lab',
 'QuantumWiring-Lab',
 'QuantumPackaging-Lab',
 'QuantumChiplet-Lab',
 'QuantumInterposer-Lab',
 'QuantumCoupler-Lab',
 'QuantumBus-Lab',
 'QuantumFluxonium-Lab',
 'QuantumTransmon-Lab',
 'QuantumFluxQubit-Lab',
 'QuantumPhaseQubit-Lab',
 'QuantumChargeQubit-Lab',
 'QuantumAndreev-Lab',
 'QuantumMajorana-Lab',
 'QuantumSemiconductorQubit-Lab',
 'QuantumGermaniumQubit-Lab',
 'QuantumGrapheneQubit-Lab',
 'QuantumSiliconCarbide-Lab',
 'QuantumModulator-Lab',
 'QuantumFrequencyConversion-Lab',
 'QuantumWDM-Lab',
 'QuantumTimeBin-Lab',
 'QuantumPathEncoding-Lab',
 'QuantumPolarization-Lab',
 'QuantumHongOuMandel-Lab',
 'QuantumBeamSplitter-Lab',
 'QuantumInterferometer-Lab',
 'QuantumDelayLine-Lab',
 'QuantumOpticalSwitch-Lab',
 'QuantumPacket-Lab',
 'QuantumEntanglementSwapping-Lab',
 'QuantumLinkLayer-Lab',
 'QuantumRepeaterNode-Lab',
 'QuantumGroundStation-Lab',
 'QuantumFreeSpace-Lab',
 'QuantumAtmospheric-Lab',
 'QuantumCompass-Lab',
 'QuantumAltimeter-Lab',
 'QuantumVelocimeter-Lab',
 'QuantumStrainSensor-Lab',
 'QuantumTorqueSensor-Lab',
 'QuantumGradiometer-Lab',
 'QuantumCurrentSensor-Lab',
 'QuantumVoltageSensor-Lab',
 'QuantumGasSensor-Lab',
 'QuantumBioSensor-Lab',
 'QuantumNanoSensor-Lab',
 'QuantumFrequencyComb-Lab',
 'QuantumSpectrometer-Lab',
 'QuantumPhaseSensor-Lab',
 'QuantumDisplacementSensor-Lab',
 'QuantumForceMicroscope-Lab',
 'QuantumSpinChain-Lab',
 'QuantumSpinLadder-Lab',
 'QuantumSpinIce-Lab',
 'QuantumKagome-Lab',
 'QuantumTriangularLattice-Lab',
 'QuantumHoneycomb-Lab',
 'QuantumKitaev-Lab',
 'QuantumHeisenberg-Lab',
 'QuantumXYModel-Lab',
 'QuantumTransverseField-Lab',
 'QuantumFermiHubbard-Lab',
 'QuantumMottInsulator-Lab',
 'QuantumAnderson-Lab',
 'QuantumErgodicity-Lab',
 'QuantumPrethermal-Lab',
 'QuantumDynamicalPhase-Lab',
 'QuantumHilbertFragment-Lab',
 'QuantumPXPModel-Lab',
 'QuantumLinkModel-Lab',
 'QuantumDimerModel-Lab',
 'QuantumPlaquette-Lab',
 'QuantumValenceBond-Lab',
 'QuantumMolecularDynamics-Lab',
 'QuantumReactionPath-Lab',
 'QuantumCatalysis-Lab',
 'QuantumEnzyme-Lab',
 'QuantumProteinFolding-Lab',
 'QuantumDrugDiscovery-Lab',
 'QuantumBatteryMaterials-Lab',
 'QuantumElectrolyte-Lab',
 'QuantumSurfaceScience-Lab',
 'QuantumSpectroscopy-Lab',
 'QuantumVibrational-Lab',
 'QuantumRotational-Lab',
 'QuantumElectronicStructure-Lab',
 'QuantumActiveSpace-Lab',
 'QuantumEmbedding-Lab',
 'QuantumSolvation-Lab',
 'QuantumClassifier-Lab',
 'QuantumClustering-Lab',
 'QuantumAnomaly-Lab',
 'QuantumForecasting-Lab',
 'QuantumVision-Lab',
 'QuantumLanguageModel-Lab',
 'QuantumAttention-Lab',
 'QuantumTransformer-Lab',
 'QuantumDiffusionModel-Lab',
 'QuantumAutoencoder-Lab',
 'QuantumBoltzmann-Lab',
 'QuantumEchoState-Lab',
 'QuantumFeatureMap-Lab',
 'QuantumDataEncoding-Lab',
 'QuantumSafeMigration-Lab',
 'QuantumCryptoInventory-Lab',
 'QuantumHNDL-Lab',
 'QuantumThreatModel-Lab',
 'QuantumKeyManagement-Lab',
 'QuantumEntropySource-Lab',
 'QuantumRandomOracle-Lab',
 'QuantumZeroKnowledge-Lab',
 'QuantumBlindComputing-Lab',
 'QuantumDelegatedComputing-Lab',
 'QuantumVerification-Lab',
 'QuantumCertification-Lab',
 'QuantumWatermark-Lab',
 'QuantumFingerprint-Lab',
 'QuantumCoinFlipping-Lab',
 'QuantumBitCommitment-Lab',
 'QuantumReferenceFrame-Lab',
 'QuantumCausality-Lab',
 'QuantumCausalOrder-Lab',
 'QuantumSwitchProcess-Lab',
 'QuantumTimeDilation-Lab',
 'QuantumGravityTest-Lab',
 'QuantumSpacetime-Lab',
 'QuantumEntropicGravity-Lab',
 'QuantumHolography-Lab',
 'QuantumAdSCFT-Lab',
 'QuantumERBridge-Lab',
 'QuantumFirewall-Lab',
 'QuantumCMB-Lab',
 'QuantumInflation-Lab',
 'QuantumDarkMatter-Lab',
 'QuantumPulseControl-Lab',
 'QuantumGRAPE-Lab',
 'QuantumCalibration-Lab',
 'QuantumCharacterization-Lab',
 'QuantumGateSet-Lab',
 'QuantumCycleBenchmark-Lab',
 'QuantumTranspiler-Lab',
 'QuantumOptimizer-Lab',
 'QuantumQubitMapping-Lab',
 'QuantumGateScheduling-Lab',
 'QuantumIR-Lab',
 'QuantumAssembly-Lab',
 'QuantumRuntime-Lab',
 'QuantumOrchestrator-Lab']
EXPECTED_MERGED = EXPECTED_ALL[:87]
EXPECTED_PLANNED = EXPECTED_ALL[87:]


def test_registry_counts_87_287_374():
    assert len(m.DIVISIONS) == 374
    assert len(m.MERGED) == 87
    assert len(m.PLANNED) == 287
    assert len(m.MERGED) + len(m.PLANNED) == 374


def test_division_names_exact_and_unique():
    assert [d["name"] for d in m.DIVISIONS] == EXPECTED_ALL
    assert [d["name"] for d in m.MERGED] == EXPECTED_MERGED
    assert [d["name"] for d in m.PLANNED] == EXPECTED_PLANNED
    assert len({d["name"] for d in m.DIVISIONS}) == 374
    assert len({d["codename"] for d in m.DIVISIONS}) == 374


def test_source_groups_and_ids():
    assert [d["id"] for d in m.DIVISIONS] == list(range(1, 375))
    assert sum(1 for d in m.MERGED if d["source_group"] == "A") == 57
    assert sum(1 for d in m.MERGED if d["source_group"] == "B") == 23
    assert sum(1 for d in m.MERGED if d["source_group"] == "C") == 7
    assert all(d["source_group"] == "planned" for d in m.PLANNED)
    assert m.PLANNED[39]["name"] == "LevitatedOptomechanics-Lab"
    assert "QuantumDotSpin-Lab" not in m.BY_NAME


def test_key_shape_equal_across_all_187():
    shapes = {tuple(k for k in d if k in m.DIVISION_KEYS) for d in m.DIVISIONS}
    assert shapes == {m.DIVISION_KEYS}
    assert all(all(d[k] not in (None, "", ()) for k in m.DIVISION_KEYS)
               for d in m.DIVISIONS)


def test_lanes():
    assert len(m.LANES) == 14
    assert sum(len(m.BY_LANE[lane]) for lane in m.LANES) == 374
    assert all(len(m.BY_LANE[lane]) > 0 for lane in m.LANES)
    assert all(d["lane"] in m.LANES for d in m.DIVISIONS)


def test_indexes_o1_complete():
    assert len(m.BY_ID) == len(m.BY_NAME) == len(m.BY_CODENAME) == 374
    assert m.find_division("187")["name"] == "QuantumPlasma-Lab"
    assert m.find_division("374")["name"] == "QuantumOrchestrator-Lab"
    assert m.find_division("q187-001")["name"] == "ACD-QUANTUM"
    assert m.find_division("QKD-Lab")["id"] == 56


@pytest.mark.parametrize("query,status", [
    ("QKD-Lab", "merged"),
    ("TopologicalQubit-Lab", "merged"),
    ("TimeCrystal-Q", "merged"),
    ("QuantumSearch-Lab", "planned"),
    ("QuantumInternet-Lab", "planned"),
    ("QuantumPlasma-Lab", "planned"),
    ("QuantumQuery-Lab", "planned"),
    ("QuantumOrchestrator-Lab", "planned"),
])
def test_router_hits_merged_and_planned(query, status):
    assert m.route(query)["status"] == status


def test_router_miss_returns_none():
    assert m.route("definitely-not-a-division-xyz") is None
    assert m.find_division("nope") is None


def test_latency_sanity():
    lat = m.latency_self_test(300)
    assert lat["lookups"] == 300
    assert 0 < lat["mean_us"] < 1000
    assert "zero network latency" in lat["note"]


def test_cycle_receipt_deterministic():
    a, b = m.q187_cycle(), m.q187_cycle()
    assert a["sha256"] == b["sha256"] and len(a["sha256"]) == 64
    assert a["order"] == list(range(1, 375))
    assert a["divisions_run"] == 374
    assert a["merged_run"] == 87 and a["planned_run"] == 287


@pytest.mark.parametrize("lane", list(m.LANES))
def test_each_lane_renders(lane):
    text = m.render_lane(lane)
    assert m.LANE_TITLES[lane] in text
    for d in m.BY_LANE[lane]:
        assert d["name"] in text


def test_render_divisions_planned_merged():
    text = m.render_divisions()
    assert "87 merged" in text and "287 planned" in text
    assert all(d["name"] in text for d in m.DIVISIONS)
    planned_text = m.render_planned()
    assert all(d["name"] in planned_text for d in m.PLANNED)
    assert "ACD-QUANTUM" not in planned_text
    merged_text = m.render_merged()
    assert all(d["name"] in merged_text for d in m.MERGED)
    assert "QuantumSearch-Lab" not in merged_text


def test_division_model_deterministic_all():
    for d in m.DIVISIONS:
        model = m.division_model(d["id"])
        assert model == m.division_model(d["id"])
        assert 0 <= model["score"] <= 100
        assert model["status"] == d["status"]


# --- SIx core layer -----------------------------------------------------------

def test_six_legal_walk_all_states():
    core = m.Q187x2Core()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        core.transition(target)
    assert {h[2] for h in core.history} == set(m.SIX_TRANSITIONS)
    assert core.state == "IDLE"


def test_six_illegal_transition_raises():
    core = m.Q187x2Core()
    with pytest.raises(m.IllegalTransitionError):
        core.transition("THINKING")


def test_six_ledger_verifies_and_tamper_fails():
    core = m.Q187x2Core()
    outcome = core.run_cycle()
    assert outcome["ledger_verified"] and core.ledger.verify()
    assert outcome["resting_state"] == "IDLE"
    core.ledger.chain[-1]["data"] = {"kind": "forged"}
    assert core.ledger.verify() is False


def test_six_gates():
    assert len(m.HOLD_GATES) == 14
    assert m.gate_check("live_quantum_hardware") is not None
    assert m.gate_check("quantum_advantage_claim") is not None
    assert m.gate_check("qkd-lab") is None
    assert "SIx CORE" in m.render_six()


def test_six_route_query():
    found = m.Q187x2Core().route_query("QKD-Lab")
    assert found["name"] == "QKD-Lab"


# --- Council layer: Argon DECIDER ----------------------------------------------

def test_argon_tier_mapping():
    assert m.argon_tier("standard") == 2048
    assert m.argon_tier("high") == 8192
    assert m.argon_tier("final") == 32768
    assert m.ARGON_SEAT["thinking_tiers"] == [2048, 8192, 32768]
    assert m.ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
    assert m.ARGON_SEAT["engine"] == "gemini-2.5-pro"
    assert m.ARGON_SEAT["live_calls"] is False
    assert m.ARGON_SEAT["can_override"] is False


def test_argon_tighten_only_and_stress_controls():
    assert m.tighten_verdict("HOLD", "PROCEED") == "HOLD"
    assert m.tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
    assert m.tighten_verdict("PROCEED", "CAUTION") == "CAUTION"
    decision = m.argon_decide()
    assert m.VERDICT_ORDER.index(decision["verdict"]) >= \
        m.VERDICT_ORDER.index(decision["base_verdict"])
    stress = decision["stages"][2]
    assert stress["controls_passed"] is True
    assert all(a["applied"] is False for a in stress["override_attempts"])


def test_argon_trace_deterministic_and_gates_force_hold():
    a, b = m.argon_decide(), m.argon_decide()
    assert a["trace_hash"] == b["trace_hash"] and len(a["trace_hash"]) == 64
    assert m.argon_decide(gated_actions=("live_quantum_hardware",))["verdict"] == "HOLD"
    assert "ARGON DECIDER" in m.render_argon()


def test_argon_key_presence_never_leaks(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert m.argon_key_present() is False
    monkeypatch.setenv("GEMINI_API_KEY", "fixture-value-not-a-real-key")
    assert m.argon_key_present() is True
    assert "fixture-value-not-a-real-key" not in m.render_argon()
    assert "fixture-value-not-a-real-key" not in m.demo_text()


def test_council_full_picture():
    council = m.council_verdict()
    assert council["six_core"]["resting_state"] == "IDLE"
    assert council["six_core"]["ledger_verified"] is True
    assert council["six_core"]["hold_gates"] == 14
    assert council["trace_hash"] == m.argon_decide()["trace_hash"]


def test_run_checks_all_pass():
    passed, total = m.run_checks()
    assert passed == total


# --- Q187x2 extension: first 187 identical + Next-187 wave ---------------------

def test_first_187_identical_to_quantum187():
    assert [d["name"] for d in m.DIVISIONS[:187]] == EXPECTED_ALL[:187]
    assert tuple(d["name"] for d in m.DIVISIONS[:187]) == m.QUANTUM187_NAMES
    assert [d["name"] for d in m.DIVISIONS[187:]] == EXPECTED_ALL[187:]


def test_next_wave_all_planned_and_boundaries():
    wave = m.DIVISIONS[187:]
    assert [d["id"] for d in wave] == list(range(188, 375))
    assert all(d["status"] == "planned" for d in wave)
    assert wave[0]["name"] == "QuantumQuery-Lab"
    assert wave[-1]["name"] == "QuantumOrchestrator-Lab"
    assert m.find_division("q187-374")["name"] == "QuantumOrchestrator-Lab"


def test_new_lanes_counts():
    assert len(m.BY_LANE["chemistry-simulation"]) == 16
    assert len(m.BY_LANE["control-software"]) == 14
    assert sum(len(m.BY_LANE[lane]) for lane in m.LANES) == 374


def test_about_txt_exactly_350():
    from pathlib import Path
    about = Path(__file__).resolve().parent.parent / "ABOUT.txt"
    assert len(about.read_text()) == 350


# --- Gemini live door (wired into the Argon DECIDER) ---------------------------

def test_gemini_door_registry_and_status(monkeypatch):
    assert m.GEMINI_DOOR["provider"] == "google-gemini"
    assert m.GEMINI_DOOR["endpoint"] == \
        "https://generativelanguage.googleapis.com/v1beta"
    assert m.GEMINI_DOOR["default_model"] == "gemini-2.5-flash"
    assert m.GEMINI_DOOR["status"] == "live-capable, key-gated"
    assert m.GEMINI_DOOR["verified_live"] is False
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    status = m.gemini_door_status()
    assert status["key_present"] is False
    assert status["state"].startswith("OFF")
    monkeypatch.setenv("GEMINI_API_KEY", "fixture-value-not-a-real-key")
    assert m.gemini_door_status()["key_present"] is True
    monkeypatch.setenv("GEMINI_MODEL", "gemini-fixture-model")
    assert m.gemini_door_status()["model"] == "gemini-fixture-model"


def test_gemini_door_no_key_off_zero_network(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    def _boom(*args, **kwargs):
        raise AssertionError("urlopen must not be called with no key")

    monkeypatch.setattr(m.urllib.request, "urlopen", _boom)
    out = m.gemini_live_decide()
    assert out["state"] == "OFF"
    assert out["network_attempts"] == 0
    assert out["live_call_made"] is False
    assert out["text"] is None
    assert out["final_verdict"] == out["base_verdict"] == \
        m.argon_decide()["verdict"]


def test_gemini_door_mocked_parser_and_tighten_only(monkeypatch):
    probe = m._gemini_door_mock_probe()
    assert probe["mocked"] is True
    assert probe["text"] == "mocked gemini reply: PROCEED"
    assert probe["live_call_made"] is True
    assert probe["ledger_verified"] is True
    assert len(probe["response_sha256"]) == 64
    # A mocked PROCEED reply can never loosen an SIx HOLD.
    assert probe["hold_final_verdict"] == "HOLD"
    assert m._gemini_door_parse({"candidates": []}) is None
    assert m._gemini_candidate_verdict("all good: PROCEED") == "PROCEED"
    assert m._gemini_candidate_verdict("unclear reply") == "CAUTION"


def test_gemini_door_key_never_leaks(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "fixture-value-not-a-real-key")
    out = m._gemini_door_mock_probe()
    assert "fixture-value-not-a-real-key" not in m.json.dumps(out)
    assert "probe-dummy-not-a-real-key" not in m.json.dumps(out)
    assert "fixture-value-not-a-real-key" not in m.demo_text()
