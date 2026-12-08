# Gridpack on EOS: /eos/cms/store/group/phys_heavyions/jianjie/MC_UPC_RhoPrime4Pi_new/fourpi_flat_PbPb5360_v1p0.tgz
# args retains the relative path used in private CRAB production.
# Set it to the production-accessible gridpack path for central jobs.

import FWCore.ParameterSet.Config as cms

externalLHEProducer = cms.EDProducer(
    "ExternalLHEProducer",
    args=cms.vstring("../fourpi_flat_PbPb5360_v1p0.tgz"),
    nEvents=cms.untracked.uint32(1000),
    numberOfParameters=cms.uint32(1),
    outputFile=cms.string("cmsgrid_final.lhe"),
    scriptName=cms.FileInPath(
        "GeneratorInterface/LHEInterface/data/run_generic_tarball_cvmfs.sh"
    ),
    generateConcurrently=cms.untracked.bool(False),
)

generator = cms.EDFilter(
    "Pythia8ConcurrentHadronizerFilter",
    maxEventsToPrint=cms.untracked.int32(1),
    pythiaPylistVerbosity=cms.untracked.int32(1),
    pythiaHepMCVerbosity=cms.untracked.bool(False),
    filterEfficiency=cms.untracked.double(1.0),
    comEnergy=cms.double(5360.0),
    PythiaParameters=cms.PSet(
        parameterSets=cms.vstring("skip_hadronization"),
        skip_hadronization=cms.vstring(
            "ProcessLevel:all = off",
            "Check:event = off",
        ),
    ),
)

ProductionFilterSequence = cms.Sequence(generator)
