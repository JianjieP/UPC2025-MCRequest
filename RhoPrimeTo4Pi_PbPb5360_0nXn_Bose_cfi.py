# Gridpack on EOS: /eos/cms/store/group/phys_heavyions/jianjie/RHOPRIME_neutron_classes_work_20261111/artifacts/rhoprime_PbPb5360_0nXn_Bose_schema2_tail1000_20261111.tgz
# args retains the relative path used in private CRAB production.
# Set it to the production-accessible gridpack path for central jobs.

import FWCore.ParameterSet.Config as cms

externalLHEProducer = cms.EDProducer("ExternalLHEProducer",
    args = cms.vstring('../rhoprime_PbPb5360_0nXn_Bose_schema2_tail1000_20261111.tgz'),
    generateConcurrently = cms.untracked.bool(False),
    nEvents = cms.untracked.uint32(1000),
    numberOfParameters = cms.uint32(1),
    outputFile = cms.string('cmsgrid_final.lhe'),
    scriptName = cms.FileInPath('GeneratorInterface/LHEInterface/data/run_generic_tarball_cvmfs.sh')
)

generator = cms.EDFilter("Pythia8ConcurrentHadronizerFilter",
    PythiaParameters = cms.PSet(
        parameterSets = cms.vstring('skip_hadronization'),
        skip_hadronization = cms.vstring(
            'ProcessLevel:all = off',
            'Check:event = off'
        )
    ),
    comEnergy = cms.double(5360.0),
    filterEfficiency = cms.untracked.double(1.0),
    maxEventsToPrint = cms.untracked.int32(1),
    pythiaHepMCVerbosity = cms.untracked.bool(False),
    pythiaPylistVerbosity = cms.untracked.int32(1)
)

ProductionFilterSequence = cms.Sequence(generator)
