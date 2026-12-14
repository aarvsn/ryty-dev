#ifndef ELFPATCHER_WINDOWS_WINDOWSTRAMPOLINEBUILDER_HPP
#define ELFPATCHER_WINDOWS_WINDOWSTRAMPOLINEBUILDER_HPP

#include <codegen/CodegenTypes.hpp>
#include <elfpatcher/macos/MacOsLoadImage.hpp>

namespace Elfpatcher::MacOs {

using namespace Elfpatcher::Windows;

class MacOsTrampolineBuilder {
public:
    void Build(const std::vector<Codegen::TrampolineSite>& sites, const MacOsLoadImage& image, std::vector<PeSection>& sections, std::uint32_t& nextRva) const;
};

}

#endif
