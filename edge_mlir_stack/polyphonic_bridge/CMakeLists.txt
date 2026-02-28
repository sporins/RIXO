cmake_minimum_required(VERSION 3.20.0)
project(PolyphonicBridge)

# Explicitly tell our project where to find the LLVM engine we are compiling in the other tab
set(LLVM_DIR "../llvm-project/build/lib/cmake/llvm")
set(MLIR_DIR "../llvm-project/build/lib/cmake/mlir")

find_package(MLIR REQUIRED CONFIG)
message(STATUS "Found MLIR: ${MLIR_DIR}")

list(APPEND CMAKE_MODULE_PATH "${MLIR_CMAKE_DIR}")
list(APPEND CMAKE_MODULE_PATH "${LLVM_CMAKE_DIR}")
include(TableGen)
include(AddLLVM)
include(AddMLIR)

# Tell the compiler where the LLVM header files live
include_directories(${LLVM_INCLUDE_DIRS})
include_directories(${MLIR_INCLUDE_DIRS})

# Create our executable application
add_executable(polyphonic_run src/BridgeMain.cpp)

# Link our app to the core MLIR engine libraries
target_link_libraries(polyphonic_run PRIVATE
  MLIRIR
  MLIRSupport
)
