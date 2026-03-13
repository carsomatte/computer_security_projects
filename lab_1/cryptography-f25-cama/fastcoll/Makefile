
BOOST_ROOT := $(shell brew --prefix boost)

CXX := g++
CXXFLAGS := -O3 -DBOOST_TIMER_ENABLE_DEPRECATED -I$(BOOST_ROOT)/include
LDFLAGS := -L$(BOOST_ROOT)/lib
LIBS := -lboost_filesystem -lboost_program_options

fastcoll: *.cpp
	$(CXX) $(CXXFLAGS) $^ $(LDFLAGS) $(LIBS) -o $@

fastcoll-static: *.cpp
	$(CXX) $(CXXFLAGS) $^ $(LDFLAGS) -Wl,-Bstatic -lboost_filesystem -lboost_program_options -Wl,-Bdynamic -o fastcoll
