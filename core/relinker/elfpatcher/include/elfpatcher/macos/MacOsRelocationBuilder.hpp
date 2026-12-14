#ifndef ELFPATCHER_MACOS_RELOCATIONBUILDER_HPP
#define ELFPATCHER_MACOS_RELOCATIONBUILDER_HPP

#include <elfpatcher/macos/MacOsLoadImage.hpp>

namespace Elfpatcher::MacOs {

// These helpers grew out of the Windows PE writer and reuse its layout
// constants and utilities.
using namespace Elfpatcher::Windows;

class MacOsRelocationBuilder {
public:
    PeRelocations Apply(MacOsLoadImage& image, const Domain::SysVDynamicSection& dynamicSection,
                        const std::vector<Domain::ProgramHeader>& headers) const;
    std::vector<std::uint8_t> BuildBaseRelocations(const std::vector<std::uint32_t>& targets) const;
};

}

#endif
